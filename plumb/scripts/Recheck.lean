import PLC
import Plants
open Lean Elab Command
partial def reach (env : Environment) (start : Name) : NameSet := Id.run do
  let mut seen : NameSet := {}
  let mut todo := [start]
  while !todo.isEmpty do
    match todo with
    | [] => break
    | n :: rest =>
      todo := rest
      if seen.contains n then continue
      seen := seen.insert n
      if let some ci := env.find? n then
        for c in ci.type.getUsedConstants do todo := c :: todo
        if let some v := (match ci with | .thmInfo t => some t.value | .defnInfo d => some d.value | _ => none) then
          for c in v.getUsedConstants do todo := c :: todo
  return seen
elab "#reaches " a:ident b:ident : command => do
  let env ← getEnv
  let r := reach env a.getId
  logInfo m!"REACH {a.getId} -> {b.getId}: {r.contains b.getId}"
#reaches PLC.Godel.first PLC.Godel.Rd
#reaches PLC.Godel.second PLC.Godel.Rd
#reaches PLC.Godel.second PLC.Godel.lnot
#reaches PLC.Godel.cantor PLC.Godel.Rd
-- plant for the reach check: cantor is known to use special, which uses Rd
elab "#axcount " p:ident : command => do
  let env ← getEnv
  let mut hit : Array (Name × Array Name) := #[]
  for (nm, _) in env.constants.toList do
    if p.getId.isPrefixOf nm && !nm.isInternal then
      let axs ← liftCoreM (Lean.collectAxioms nm)
      if axs.size > 0 && !(nm.toString.endsWith "injEq") then hit := hit.push (nm, axs)
  logInfo m!"AXIOMS {p.getId} (non-injEq): {hit}"
#axcount PLC
#axcount Plants
