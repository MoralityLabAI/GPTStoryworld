import StoryworldLean

open StoryworldLean
open StoryworldLean.Codec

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
  | ["--bundle", path] => runBundleCheck path
  | [path] => runBundleCheck path
  | _ =>
    IO.println "StoryworldLean v0.1.0 — Kernel-verified Hilbert Space, Metric Distance, Standards & Thoroughness Library"
    IO.println s!"  SCALE = {SCALE} (1.0000 exact fixed-point)"
    IO.println s!"  Default HGW-03 Dirac weights (x4): actual={EpistemicLayer.actual.defaultWeight}, p1={EpistemicLayer.p1.defaultWeight}, p2={EpistemicLayer.p2.defaultWeight}"
    IO.println "  Usage: storyworld_check --bundle <world.swlean>"
    IO.println "         python tools/lean_storyworld_generator.py <storyworld.json>"
    return 0
