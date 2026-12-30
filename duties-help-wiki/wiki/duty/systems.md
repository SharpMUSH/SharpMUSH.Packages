Duties roll with a **sheet system**, installed as a bridge package such as `duties-d20` or
`duties-fate`. Without one, duties can be written but not checked or played. With several,
`+config duties/system` picks one by name.

A bridge fills the `duties/providers` slot with `` PROVIDER`<NAME> ``, holding its system's object. That object
answers:

- `` FN`DUTIES`TRAITS ``: a JSON array of `{"key","label","group","always"}`. `always` marks traits
  everyone can roll.
- `` FN`DUTIES`CHECK ``: one roll, given `%<roller>`, `%<trait>`, `%<difficulty>`, `%<mods>` and
  `%<context>`. It returns `{"tier","text"}`, the tier one of crit-fail, fail, partial, success or
  crit-success.
- `` FN`DUTIES`REWARDS ``: a JSON array of `{"kind","label","fields":[{"key","type"}]}`.
- `` ON`DUTIES`GRANT ``: triggered with `%<roller>`, `%<reward>` (JSON with `kind`, `repeat` and
  the fields) and `%<context>`.
- Optional: `` FN`DUTIES`TRAINED `` and `` FN`DUTIES`CAN `` (1 or 0 for `%<roller>` and `%<trait>`),
  and `` FN`DUTIES`FALLBACK `` (the trait Improvise rolls).

Other bridges add to `+duty` through `` EXTENSION`<NAME> ``, filling the `duties/extensions` slot; see
[[+help duty/extensions|help:duties.duty/extensions]].
