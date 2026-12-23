# Distance between two Maya inscriptions

Tikal Stela 29 carries the Long Count 8.12.14.8.15, and the Leiden Plaque 8.14.3.1.12.
Both count days from one starting point, so the span between them is a subtraction of two `Time` values, with no calendar or epoch involved.

`demo.py` builds each inscription from `Baktun`, `Katun`, `Tun`, `Winal`, and `Kin`, subtracts them, and reads the result three ways.
`distance.py` writes a span in dotted notation from the five places of `long_count`.

```console
$ python demo.py
Tikal Stela 29    8.12.14.8.15
Leiden Plaque     8.14.3.1.12
Distance number   0.1.8.10.17
  in days         10297 d
  in Julian years 28.19 a
```
