import sys,pathlib; sys.path.insert(0,".")
import neo2; f=pathlib.Path("neo2_preise.json"); neo2.holen(f); print("JSON",f.read_text()); neo2.holen(f); print("JSON2",f.read_text())
for a in neo2.angebote_lesen(neo2._holen(neo2.QUELLE)): print("A",{k:(v[:60] if isinstance(v,str) else v) for k,v in a.items()})
