import StoryworldLean

open StoryworldLean
open StoryworldLean.Codec

/-! ## HG-LEAN-01 Exact Rational Parsing & Native Replay Harnesses -/

def trimS (s : String) : String := s.trimAscii.toString

def parseQStr (s : String) : Option Q :=
  let parts := (trimS s).splitOn "/"
  match parts with
  | [nStr] =>
    match (trimS nStr).toInt? with
    | some n => some (Q.ofInt n)
    | none => none
  | [nStr, dStr] =>
    match (trimS nStr).toInt?, (trimS dStr).toNat? with
    | some n, some d =>
      if h : 0 < d then some (Q.norm ⟨n, d, h⟩) else none
    | _, _ => none
  | _ => none

def qToStr (a : Q) : String :=
  let n := Q.norm a
  s!"{n.num}/{n.den}"

def parseNatListComma (s : String) : List Nat :=
  let ts := trimS s
  if ts.isEmpty || ts == "-" then []
  else (ts.splitOn ",").filterMap (fun t => (trimS t).toNat?)

def parseQListComma (s : String) : Option (List Q) :=
  let toks := ((trimS s).splitOn ",").filter (fun t => !(trimS t).isEmpty)
  toks.mapM parseQStr

def parseQMatrixSemi (s : String) : Option (List (List Q)) :=
  let rows := ((trimS s).splitOn ";").filter (fun t => !(trimS t).isEmpty)
  rows.mapM parseQListComma

/-- Parse one packet token: `pid:sourceRoot:slotId:mask:relNum/relDen:obsBit01:recip1,recip2:retractsOrNeg1` -/
def parsePacketTok (tok : String) : Option ObsPacket :=
  match (trimS tok).splitOn ":" with
  | [pidS, srS, slS, mS, relS, bitS, recS, retS] => do
    let pid ← (trimS pidS).toNat?
    let sr ← (trimS srS).toNat?
    let sl ← (trimS slS).toNat?
    let m ← (trimS mS).toNat?
    let rel ← parseQStr relS
    let bit := trimS bitS == "1"
    let recs := parseNatListComma recS
    let rts := trimS retS
    let retr : Option Nat :=
      if rts == "-1" || rts == "-" || rts.isEmpty then none
      else rts.toNat?
    some { packetId := pid, sourceRoot := sr, slotId := sl, targetMask := m,
           reliability := rel, observedBit := bit, recipients := recs, retractsSlot := retr }
  | _ => none

/-- Replay TS-HG-03 / Cairo exact Bayesian filtration fixtures via `StoryworldLean.exactFiltration`.
    Input TSV columns:
      `case_id \t nBits \t agentId \t targetMask \t dir01 \t mode(exact|naive) \t packets_semi \t expected_q` -/
def runBayesReplay (tsvPath : System.FilePath) : IO UInt32 := do
  let raw ← IO.FS.readFile tsvPath
  let lines := (raw.splitOn "\n").filter (fun l => let t := trimS l; !t.isEmpty && !t.startsWith "#")
  let mut total : Nat := 0
  let mut matched : Nat := 0
  let t0 ← IO.monoNanosNow
  for line in lines do
    let cols := (trimS line).splitOn "\t"
    match cols with
    | [caseId, nBitsS, agentS, maskS, dirS, modeS, pktsS, expS] =>
      match (trimS nBitsS).toNat?, (trimS agentS).toNat?, (trimS maskS).toNat?, parseQStr expS with
      | some nBits, some agent, some mask, some expQ =>
        let dir := trimS dirS == "1"
        let pTrim := trimS pktsS
        let pktToks := if pTrim == "-" || pTrim.isEmpty then [] else pTrim.splitOn ";"
        match pktToks.mapM parsePacketTok with
        | none =>
          IO.eprintln s!"BAYES_PARSE_ERROR case={caseId}"
          return 4
        | some pkts =>
          let post :=
            if trimS modeS == "naive" then
              let nStates := Nat.pow 2 nBits
              let init := uniformDist nStates (Nat.pow_pos (by omega))
              applyPacketStream nBits init (authorizedPackets agent pkts)
            else
              exactFiltration nBits agent pkts
          let prob := marginalParityProb nBits post mask dir
          let ok := decide (prob ≈q expQ)
          total := total + 1
          if ok then matched := matched + 1
          IO.println s!"BAYES_CASE\t{caseId}\t{qToStr prob}\t{qToStr expQ}\t{ok}"
      | _, _, _, _ =>
        IO.eprintln s!"BAYES_COL_ERROR line={line}"
        return 4
    | _ =>
      IO.eprintln s!"BAYES_FORMAT_ERROR cols={cols.length}"
      return 4
  let t1 ← IO.monoNanosNow
  let elapsedUs := (t1 - t0) / 1000
  IO.println s!"BAYES_SUMMARY\ttotal={total}\tmatched={matched}\telapsed_us={elapsedUs}"
  if matched == total then return 0 else return 2

/-- Replay PP2 bimatrix games and certify `1/5`-Nash & exact rational regrets via `StoryworldLean.certifyPP2EpsNash`.
    Input TSV columns:
      `case_id \t R_matrix \t C_matrix \t x_vec \t y_vec \t exp_rA \t exp_rB \t exp_cert(0|1)` -/
def runPP2Replay (tsvPath : System.FilePath) : IO UInt32 := do
  let raw ← IO.FS.readFile tsvPath
  let lines := (raw.splitOn "\n").filter (fun l => let t := trimS l; !t.isEmpty && !t.startsWith "#")
  let mut total : Nat := 0
  let mut matched : Nat := 0
  let t0 ← IO.monoNanosNow
  for line in lines do
    let cols := (trimS line).splitOn "\t"
    match cols with
    | [caseId, rS, cS, xS, yS, expRAS, expRBS, expCertS] =>
      match parseQMatrixSemi rS, parseQMatrixSemi cS, parseQListComma xS, parseQListComma yS,
            parseQStr expRAS, parseQStr expRBS with
      | some R, some C, some x, some y, some expRA, some expRB =>
        let g : PP2Bimatrix := { R := R, C := C }
        let rA := g.rowRegret x y
        let rB := g.colRegret x y
        let cert := certifyPP2EpsNash g x y
        let ec := trimS expCertS
        let expCert := ec == "1" || ec == "true"
        let ok := decide (rA ≈q expRA) && decide (rB ≈q expRB) && (cert == expCert)
        total := total + 1
        if ok then matched := matched + 1
        IO.println s!"PP2_CASE\t{caseId}\t{qToStr rA}\t{qToStr rB}\t{cert}\t{ok}"
      | _, _, _, _, _, _ =>
        IO.eprintln s!"PP2_PARSE_ERROR case={caseId}"
        return 4
    | _ =>
      IO.eprintln s!"PP2_FORMAT_ERROR cols={cols.length}"
      return 4
  let t1 ← IO.monoNanosNow
  let elapsedUs := (t1 - t0) / 1000
  IO.println s!"PP2_SUMMARY\ttotal={total}\tmatched={matched}\telapsed_us={elapsedUs}"
  if matched == total then return 0 else return 2

/-- Parse transitions string: `prob@next@rew,prob@next@rew,...` -/
def parseTransList (s : String) : Option (List HistTrans) :=
  let ts := trimS s
  if ts.isEmpty || ts == "-" then some []
  else
    (ts.splitOn ",").mapM (fun tok =>
      match (trimS tok).splitOn "@" with
      | [pS, nS, rS] => do
        let p ← parseQStr pS
        let nxt ← (trimS nS).toNat?
        let r ← parseQStr rS
        some { prob := p, next := nxt, reward := r }
      | _ => none)

/-- Fast array-backed bottom-up exact Bellman DP over a finite-horizon `HistoryMDP`
    (mathematically identical to `VVal` / `QVal`, used to benchmark Lean verifier runtime
    and rational operation counts before vs after compactification!). -/
structure FiniteMDPData where
  nStates      : Nat
  horizon      : Nat
  legalActions : Array (List Nat)
  transitions  : Array (List (Nat × List HistTrans))
  terminalVals : Array Q

def evalFiniteMDP (d : FiniteMDPData) : Array Q × Nat := Id.run do
  let mut v : Array Q := d.terminalVals
  let mut qOps : Nat := 0
  for _ in List.range d.horizon do
    let mut vNext : Array Q := Array.replicate d.nStates Q.zero
    for s in List.range d.nStates do
      let acts := d.legalActions.getD s []
      let transForS := d.transitions.getD s []
      let mut best : Option Q := none
      for a in acts do
        let trs := match transForS.find? (fun p => p.1 == a) with
          | some (_, l) => l
          | none => []
        let mut acc : Q := Q.zero
        for tr in trs do
          let vNxt := v.getD tr.next Q.zero
          acc := Q.norm (Q.add acc (Q.mul tr.prob (Q.add tr.reward vNxt)))
          qOps := qOps + 3
        best := match best with
          | none => some acc
          | some cur => some (qMax2 cur acc)
      vNext := vNext.set! s (best.getD Q.zero)
    v := vNext
  return (v, qOps)

def parseFiniteMDP (lines : List String) : Option (FiniteMDPData × Nat) := do
  match lines with
  | [] => none
  | hdr :: rest =>
    match (trimS hdr).splitOn "\t" with
    | ["MDP", nS, hS, _] =>
      let nStates ← (trimS nS).toNat?
      let horizon ← (trimS hS).toNat?
      let mut legalArr : Array (List Nat) := Array.replicate nStates []
      let mut transArr : Array (List (Nat × List HistTrans)) := Array.replicate nStates []
      let mut termArr : Array Q := Array.replicate nStates Q.zero
      let mut transCount : Nat := 0
      for l in rest do
        match (trimS l).splitOn "\t" with
        | ["STATE", sidS, tvS, actsS, trSpecS] =>
          let sid ← (trimS sidS).toNat?
          let tv ← parseQStr tvS
          let acts := parseNatListComma actsS
          let mut actPairs : List (Nat × List HistTrans) := []
          let trTrim := trimS trSpecS
          if !trTrim.isEmpty && trTrim != "-" then
            for chunk in trTrim.splitOn ";" do
              match (trimS chunk).splitOn "=" with
              | [aS, tListS] =>
                let a ← (trimS aS).toNat?
                let trs ← parseTransList tListS
                transCount := transCount + trs.length
                actPairs := actPairs ++ [(a, trs)]
              | _ => none
          if sid < nStates then
            legalArr := legalArr.set! sid acts
            transArr := transArr.set! sid actPairs
            termArr := termArr.set! sid tv
        | _ => none
      some ({ nStates := nStates, horizon := horizon, legalActions := legalArr,
              transitions := transArr, terminalVals := termArr }, transCount)
    | _ => none

/-- Benchmark Lean 4 Bellman verification on a pair of full vs compactified MDPs and verify
    the `approx_compactification_value_loss_bound` (`|V(s) - Ṽ(q(s))| ≤ certBound`) on every state! -/
def runCompactBench (path : System.FilePath) : IO UInt32 := do
  let raw ← IO.FS.readFile path
  let allLines := (raw.splitOn "\n").map trimS |>.filter (fun l => !l.isEmpty && !l.startsWith "#")
  let mut caseId := ""
  let mut certBound := Q.zero
  let mut qmap : Array Nat := #[]
  let mut fullLines : List String := []
  let mut quotLines : List String := []
  let mut sectionMode := 0
  for l in allLines do
    if l.startsWith "BENCH\t" then
      match l.splitOn "\t" with
      | ["BENCH", cid, cbS, qmS] =>
        caseId := cid
        certBound := (parseQStr cbS).getD Q.zero
        qmap := (parseNatListComma qmS).toArray
      | _ => return 4
    else if l == "---FULL---" then
      sectionMode := 1
    else if l == "---QUOT---" then
      sectionMode := 2
    else if sectionMode == 1 then
      fullLines := fullLines ++ [l]
    else if sectionMode == 2 then
      quotLines := quotLines ++ [l]
  match parseFiniteMDP fullLines, parseFiniteMDP quotLines with
  | some (fMdp, fTrans), some (qMdp, qTrans) =>
    let t0 ← IO.monoNanosNow
    let (vFull, opsFull) := evalFiniteMDP fMdp
    let t1 ← IO.monoNanosNow
    let (vQuot, opsQuot) := evalFiniteMDP qMdp
    let t2 ← IO.monoNanosNow
    let fullUs := (t1 - t0) / 1000
    let quotUs := (t2 - t1) / 1000
    let mut maxErr : Q := Q.zero
    let mut allWithinBound : Bool := true
    for s in List.range fMdp.nStates do
      let qs := qmap.getD s 0
      let vf := vFull.getD s Q.zero
      let vq := vQuot.getD qs Q.zero
      let err := Q.norm (Q.abs (Q.sub vf vq))
      if !(err ≤q maxErr) then maxErr := err
      if !(err ≤q certBound) then allWithinBound := false
    let rootFull := vFull.getD 0 Q.zero
    let rootQuot := vQuot.getD (qmap.getD 0 0) Q.zero
    IO.println s!"COMPACT_BENCH\tcase={caseId}\tfull_states={fMdp.nStates}\tquot_states={qMdp.nStates}\tfull_trans={fTrans}\tquot_trans={qTrans}\tfull_ops={opsFull}\tquot_ops={opsQuot}\tfull_us={fullUs}\tquot_us={quotUs}\troot_full={qToStr rootFull}\troot_quot={qToStr rootQuot}\tmax_err={qToStr maxErr}\tcert_bound={qToStr certBound}\tbound_ok={allWithinBound}"
    if allWithinBound then return 0 else return 2
  | _, _ =>
    IO.eprintln s!"COMPACT_PARSE_ERROR: {path}"
    return 4

def runBundleCheck (bundlePath : System.FilePath) : IO UInt32 := do
  let raw ← IO.FS.readFile bundlePath
  let normalized := (raw.replace "\r" " ").replace "\n" " "
  match parseBundle normalized with
  | none =>
    IO.eprintln s!"LEAN_NATIVE_ERROR: failed to parse .swlean bundle: {bundlePath}"
    return 4
  | some b =>
    let w := b.world
    let cfg := b.cfg
    let cert := b.cert
    let c0 := checkFirstPassZeroDefect w
    let cDag := checkDagRanks w cert.dagRanks
    let c1 := verifyAllEncountersAttainable w cert.encounterWitnesses
    let c2 := verifyAllGatedOptionsAttainable w cert.gatedOptionWitnesses
    let c3a := checkAllInclinationsWellScoped w
    let c3b := verifyAllOptionsDecisionRelevant w cert.inclinationFlips
    let c4 := checkAllEffectsProportionate w cfg cert.horizon cert.dagDepths
    let cAll := verifyFullThoroughness w cfg cert
    let parityOk := match b.expected with
      | none => true
      | some e =>
        (c0 == e.firstPass) && (cDag == e.dagAcyclic) && (c1 == e.check1Enc) &&
        (c2 == e.check2Gated) && (c3a == e.check3Scope) && (c3b == e.check3Flips) &&
        (c4 == e.check4Eff) && (cAll == e.allPass)
    IO.println s!"LEAN_NATIVE_RESULT title={w.title} encs={w.encounters.length} vars={w.vars.length} first_pass={c0} dag_acyclic={cDag} check1_encounters={c1} check2_gated={c2} check3_scoped={c3a} check3_flips={c3b} check4_effects={c4} all_pass={cAll} parity_ok={parityOk}"
    if parityOk then return 0 else return 2

def main (args : List String) : IO UInt32 := do
  match args with
  | ["--bundle", path]         => runBundleCheck path
  | ["--replay-bayes", path]   => runBayesReplay path
  | ["--replay-pp2", path]     => runPP2Replay path
  | ["--replay-compact", path] => runCompactBench path
  | [path]                     => runBundleCheck path
  | _ =>
    IO.println "StoryworldLean v0.2.0 (HG-LEAN-01) — Kernel-verified Hilbert Geometry, Epistemic Attainability, Hypergame Bayes & Compactification"
    IO.println s!"  SCALE = {SCALE} (1.0000 exact fixed-point)"
    IO.println s!"  Default HGW-03 Dirac weights (x4): actual={EpistemicLayer.actual.defaultWeight}, p1={EpistemicLayer.p1.defaultWeight}, p2={EpistemicLayer.p2.defaultWeight}"
    IO.println "  Usage: storyworld_check --bundle <world.swlean>"
    IO.println "         storyworld_check --replay-bayes <cases.tsv>"
    IO.println "         storyworld_check --replay-pp2 <pp2_games.tsv>"
    IO.println "         storyworld_check --replay-compact <compact_bench.tsv>"
    return 0
