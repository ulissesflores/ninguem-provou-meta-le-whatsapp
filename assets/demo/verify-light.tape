# Records the integrity check and the verification run. Run from the repository root: vhs assets/demo/verify-light.tape
Output assets/demo/verify-light.gif
Set Shell "bash"
Set FontSize 16
Set Width 1100
Set Height 250
Set Padding 20
Set Theme "Github"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "clear" Enter
Show
Type "python3 -I code/make_provenance.py --verify" Sleep 500ms Enter
Sleep 2s
Type "python3 -I code/verificar.py" Sleep 500ms Enter
Sleep 4s
