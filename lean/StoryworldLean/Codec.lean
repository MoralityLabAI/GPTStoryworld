/-
  StoryworldLean/Codec.lean

  Zero-dependency linear-time prefix-token parser for compact `.swlean`
  storyworld verification bundles. Enables the compiled `storyworld_check`
  binary (built directly from the kernel-verified `StoryworldLean` library)
  to verify 100–300+ encounter epics in milliseconds with exact parity.
-/

import StoryworldLean.ExactRat
import StoryworldLean.SweepWeave
import StoryworldLean.Standards
import StoryworldLean.Thoroughness

namespace StoryworldLean.Codec

structure Cursor where
  toks : Array String
  pos  : Nat

def Cursor.next (c : Cursor) : Option (String × Cursor) :=
  if h : c.pos < c.toks.size then
    some (c.toks[c.pos], { c with pos := c.pos + 1 })
  else
    none

def parseNat (c : Cursor) : Option (Nat × Cursor) := do
  let (t, c') ← c.next
  let n ← t.toNat?
  some (n, c')

def parseInt (c : Cursor) : Option (Int × Cursor) := do
  let (t, c') ← c.next
  let i ← t.toInt?
  some (i, c')

def parseBool01 (c : Cursor) : Option (Bool × Cursor) := do
  let (n, c') ← parseNat c
  some (n != 0, c')

def expectTok (expected : String) (c : Cursor) : Option Cursor := do
  let (t, c') ← c.next
  if t == expected then some c' else none

def parseListN {α : Type} (p : Cursor → Option (α × Cursor)) : Nat → Cursor → Option (List α × Cursor)
  | 0, c => some ([], c)
  | k + 1, c => do
    let (x, c1) ← p c
    let (xs, c2) ← parseListN p k c1
    some (x :: xs, c2)

def parseNatList (c : Cursor) : Option (List Nat × Cursor) := do
  let (k, c1) ← parseNat c
  parseListN parseNat k c1

def parseIntList (c : Cursor) : Option (List Int × Cursor) := do
  let (k, c1) ← parseNat c
  parseListN parseInt k c1

mutual
  def parseNumExpr : Nat → Cursor → Option (NumExpr × Cursor)
    | 0, _ => none
    | fuel + 1, c => do
      let (tag, c1) ← c.next
      match tag with
      | "C" =>
        let (v, c2) ← parseInt c1
        some (.const v, c2)
      | "V" =>
        let (idx, c2) ← parseNat c1
        let (coeff, c3) ← parseInt c2
        some (.var idx coeff, c3)
      | "A" =>
        let (a, c2) ← parseNumExpr fuel c1
        let (b, c3) ← parseNumExpr fuel c2
        some (.add a b, c3)
      | "U" =>
        let (a, c2) ← parseNumExpr fuel c1
        let (b, c3) ← parseNumExpr fuel c2
        some (.sub a b, c3)
      | "M" =>
        let (a, c2) ← parseNumExpr fuel c1
        let (b, c3) ← parseNumExpr fuel c2
        some (.mul a b, c3)
      | "B" =>
        let (a, c2) ← parseNumExpr fuel c1
        some (.abs a, c2)
      | "X" =>
        let (a, c2) ← parseNumExpr fuel c1
        let (b, c3) ← parseNumExpr fuel c2
        some (.max a b, c3)
      | "N" =>
        let (a, c2) ← parseNumExpr fuel c1
        let (b, c3) ← parseNumExpr fuel c2
        some (.min a b, c3)
      | "D" =>
        let (a, c2) ← parseNumExpr fuel c1
        let (k, c3) ← parseNat c2
        some (.divNat a k, c3)
      | "G" =>
        let (cur, c2) ← parseNumExpr fuel c1
        let (d, c3) ← parseNumExpr fuel c2
        some (.nudge cur d, c3)
      | "L" =>
        let (a, c2) ← parseNumExpr fuel c1
        let (b, c3) ← parseNumExpr fuel c2
        let (w, c4) ← parseNumExpr fuel c3
        some (.blend a b w, c4)
      | "I" =>
        let (cond, c2) ← parseBoolExpr fuel c1
        let (t, c3) ← parseNumExpr fuel c2
        let (f, c4) ← parseNumExpr fuel c3
        some (.ite cond t f, c4)
      | _ => none

  def parseBoolExpr : Nat → Cursor → Option (BoolExpr × Cursor)
    | 0, _ => none
    | fuel + 1, c => do
      let (tag, c1) ← c.next
      match tag with
      | "T" => some (.bconst true, c1)
      | "F" => some (.bconst false, c1)
      | "P" =>
        let (opS, c2) ← c1.next
        let op ← match opS with
          | "ge" => some CmpOp.gte
          | "le" => some CmpOp.lte
          | "gt" => some CmpOp.gt
          | "lt" => some CmpOp.lt
          | "eq" => some CmpOp.eq
          | "ne" => some CmpOp.neq
          | _ => none
        let (a, c3) ← parseNumExpr fuel c2
        let (b, c4) ← parseNumExpr fuel c3
        some (.cmp op a b, c4)
      | "&" =>
        let (a, c2) ← parseBoolExpr fuel c1
        let (b, c3) ← parseBoolExpr fuel c2
        some (.and a b, c3)
      | "|" =>
        let (a, c2) ← parseBoolExpr fuel c1
        let (b, c3) ← parseBoolExpr fuel c2
        some (.or a b, c3)
      | "!" =>
        let (a, c2) ← parseBoolExpr fuel c1
        some (.not a, c2)
      | _ => none
end

def parseVarSpec (c : Cursor) : Option (VarSpec × Cursor) := do
  let (vid, c1) ← c.next
  let (ch, c2) ← c1.next
  let (layerN, c3) ← parseNat c2
  let layer : EpistemicLayer :=
    match layerN with
    | 1 => .p1
    | 2 => .p2
    | _ => .actual
  let (wt, c4) ← parseInt c3
  let (iv, c5) ← parseInt c4
  some ({ id := vid, character := ch, keyring := [vid], layer := layer, weight := wt, initVal := iv }, c5)

def parseSpool (c : Cursor) : Option (Spool × Cursor) := do
  let (sid, c1) ← c.next
  let (sa, c2) ← parseBool01 c1
  let (encs, c3) ← parseNatList c2
  some ({ id := sid, startsActive := sa, encounters := encs }, c3)

def parseEffect (fuel : Nat) (c : Cursor) : Option (Effect × Cursor) := do
  let (tag, c1) ← c.next
  match tag with
  | "B" =>
    let (tv, c2) ← parseNat c1
    let (e, c3) ← parseNumExpr fuel c2
    some (.setBNumber tv e, c3)
  | "S" =>
    let (sid, c2) ← parseNat c1
    let (act, c3) ← parseBool01 c2
    some (.setSpool sid act, c3)
  | _ => none

def parseReaction (fuel : Nat) (c : Cursor) : Option (Reaction × Cursor) := do
  let (rid, c1) ← c.next
  let (consI, c2) ← parseInt c1
  let cons : Option Nat := if consI < 0 then none else some consI.toNat
  let (wc, c3) ← parseNat c2
  let (des, c4) ← parseNumExpr fuel c3
  let (nEffs, c5) ← parseNat c4
  let (effs, c6) ← parseListN (parseEffect fuel) nEffs c5
  some ({ id := rid, consequence := cons, desirability := des, effects := effs, wordCount := wc }, c6)

def parseOptionSpec (fuel : Nat) (c : Cursor) : Option (OptionSpec × Cursor) := do
  let (oid, c1) ← c.next
  let (vis, c2) ← parseBoolExpr fuel c1
  let (perf, c3) ← parseBoolExpr fuel c2
  let (nRxns, c4) ← parseNat c3
  let (rxns, c5) ← parseListN (parseReaction fuel) nRxns c4
  some ({ id := oid, visibility := vis, performability := perf, reactions := rxns }, c5)

def parseEncounter (fuel : Nat) (c : Cursor) : Option (Encounter × Cursor) := do
  let (eid, c1) ← c.next
  let (isEnd, c2) ← parseBool01 c1
  let (isSec, c3) ← parseBool01 c2
  let (earliest, c4) ← parseNat c3
  let (latest, c5) ← parseNat c4
  let (wc, c6) ← parseNat c5
  let (spools, c7) ← parseNatList c6
  let (acc, c8) ← parseBoolExpr fuel c7
  let (des, c9) ← parseNumExpr fuel c8
  let (nOpts, c10) ← parseNat c9
  let (opts, c11) ← parseListN (parseOptionSpec fuel) nOpts c10
  some ({
    id := eid
    title := eid
    isEnding := isEnd
    isSecret := isSec
    earliestTurn := earliest
    latestTurn := latest
    spools := spools
    acceptability := acc
    desirability := des
    options := opts
    wordCount := wc
  }, c11)

def parseConfig (c : Cursor) : Option (ThoroughnessConfig × Cursor) := do
  let c1 ← expectTok "CFG" c
  let (cn, c2) ← parseInt c1
  let (cd, c3) ← parseInt c2
  let (sn, c4) ← parseInt c3
  let (sd, c5) ← parseInt c4
  let (dn, c6) ← parseInt c5
  let (dd, c7) ← parseInt c6
  let (acyc, c8) ← parseBool01 c7
  some ({
    maxCoordNum := cn
    maxCoordDen := cd
    minStepNum := sn
    minStepDen := sd
    maxDiracNum := dn
    maxDiracDen := dd
    requireAcyclic := acyc
  }, c8)

def parseEncWitness (c : Cursor) : Option ((Nat × List Nat) × Cursor) := do
  let (eid, c1) ← parseNat c
  let (path, c2) ← parseNatList c1
  some ((eid, path), c2)

def parseGatedWitness (c : Cursor) : Option ((Nat × Nat × List Nat) × Cursor) := do
  let (eid, c1) ← parseNat c
  let (oid, c2) ← parseNat c1
  let (path, c3) ← parseNatList c2
  some ((eid, oid, path), c3)

def parseFlipWitness (c : Cursor) : Option ((Nat × Nat × State × State) × Cursor) := do
  let (eid, c1) ← parseNat c
  let (oid, c2) ← parseNat c1
  let (s1, c3) ← parseIntList c2
  let (s2, c4) ← parseIntList c3
  some ((eid, oid, s1, s2), c4)

def parseCertificate (c : Cursor) : Option (ThoroughnessCertificate × Cursor) := do
  let c1 ← expectTok "CERT" c
  let (h, c2) ← parseNat c1
  let (ranks, c3) ← parseNatList c2
  let (depths, c4) ← parseNatList c3
  let (nEncW, c5) ← parseNat c4
  let (encW, c6) ← parseListN parseEncWitness nEncW c5
  let (nGateW, c7) ← parseNat c6
  let (gateW, c8) ← parseListN parseGatedWitness nGateW c7
  let (nFlips, c9) ← parseNat c8
  let (flips, c10) ← parseListN parseFlipWitness nFlips c9
  some ({
    horizon := h
    dagRanks := ranks
    dagDepths := depths
    encounterWitnesses := encW
    gatedOptionWitnesses := gateW
    inclinationFlips := flips
  }, c10)

structure ExpectedFlags where
  firstPass   : Bool
  dagAcyclic  : Bool
  check1Enc   : Bool
  check2Gated : Bool
  check3Scope : Bool
  check3Flips : Bool
  check4Eff   : Bool
  allPass     : Bool
  deriving DecidableEq, Repr, BEq

def parseExpected (c : Cursor) : Option (ExpectedFlags × Cursor) := do
  let c1 ← expectTok "EXP" c
  let (b0, c2) ← parseBool01 c1
  let (b1, c3) ← parseBool01 c2
  let (b2, c4) ← parseBool01 c3
  let (b3, c5) ← parseBool01 c4
  let (b4, c6) ← parseBool01 c5
  let (b5, c7) ← parseBool01 c6
  let (b6, c8) ← parseBool01 c7
  let (b7, c9) ← parseBool01 c8
  some ({
    firstPass := b0
    dagAcyclic := b1
    check1Enc := b2
    check2Gated := b3
    check3Scope := b4
    check3Flips := b5
    check4Eff := b6
    allPass := b7
  }, c9)

structure Bundle where
  world    : Storyworld
  cfg      : ThoroughnessConfig
  cert     : ThoroughnessCertificate
  expected : Option ExpectedFlags

/-- Parse an entire `.swlean` text bundle into `(Storyworld, Config, Certificate, ExpectedFlags?)`. -/
def parseBundle (text : String) : Option Bundle := do
  let toks := (text.splitOn " ").filter (fun s => !s.isEmpty) |>.toArray
  let fuel := 256
  let c0 : Cursor := { toks := toks, pos := 0 }
  let c1 ← expectTok "SWLEAN1" c0
  let (title, c2) ← c1.next
  let (startEnc, c3) ← parseNat c2
  let c4 ← expectTok "VARS" c3
  let (nVars, c5) ← parseNat c4
  let (vars, c6) ← parseListN parseVarSpec nVars c5
  let c7 ← expectTok "SPOOLS" c6
  let (nSpools, c8) ← parseNat c7
  let (spools, c9) ← parseListN parseSpool nSpools c8
  let c10 ← expectTok "ENCS" c9
  let (nEncs, c11) ← parseNat c10
  let (encs, c12) ← parseListN (parseEncounter fuel) nEncs c11
  let (cfg, c13) ← parseConfig c12
  let (cert, c14) ← parseCertificate c13
  let exp? := match parseExpected c14 with
    | some (e, _) => some e
    | none => none
  let world : Storyworld := {
    title := title
    vars := vars
    spools := spools
    encounters := encs
    startEncounter := startEnc
  }
  some { world := world, cfg := cfg, cert := cert, expected := exp? }

end StoryworldLean.Codec
