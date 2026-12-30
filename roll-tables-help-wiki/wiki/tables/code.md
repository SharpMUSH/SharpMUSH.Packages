Two functions on the Roll Tables Functions object answer any object's code. Each checks that the enactor may read the table.

- ``u(<functions>/FN`TABLE`ROLL,<name>)``: one roll's result, or nothing when a die lands on a number no row holds.
- ``u(<functions>/FN`TABLE`LOOKUP,<name>,<key>)``: the row a number falls in, such as row `11-16` for 14, or the row whose key is `<key>`.

Both give `#-1 NO SUCH TABLE` for a table that does not exist or that the enactor may not read, and the lookup gives `#-1 NO SUCH ROW` when nothing matches.

```
think u(<functions>/FN`TABLE`LOOKUP,tide,low)
```

Output: Low water: the causeway is dry and the sands are open

## Rows that roll other tables

A row's result is evaluated when it is rolled, as the Roll Tables Data object, so a row can roll another table. What you type into `+table/row` is evaluated once, as you, so type the call with its brackets escaped, ``\[u(FN`TABLE`ROLL,<name>)\]``: it is stored as code and runs at each roll. Rolls nest at most five deep; a sixth shows as too deep to roll.

```
+table/row weather/7=20|Storm: [u(FN`TABLE`ROLL,squall)]
```

Output: a confirmation; rolling a 20 on weather then rolls on squall as well.
