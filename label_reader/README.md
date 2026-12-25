# How the label reading test was run

[Open Food Facts' own software](https://github.com/openfoodfacts/openfoodfacts-server) read the same 7,847 ingredient lists three times, in its official Docker image, on 25 December 2026:

1. **Before**: that day's version (`aa78677`) without the lines added by [#15802](https://github.com/openfoodfacts/openfoodfacts-server/pull/15802) and [#15814](https://github.com/openfoodfacts/openfoodfacts-server/pull/15814)
2. **Now**: that day's version
3. **Next**: that day's version with the fix for additive numbers written without an E ([#15992](https://github.com/openfoodfacts/openfoodfacts-server/pull/15992), waiting for review)

`read_labels.pl` counts the ingredients the software finds and the ones it does not recognise. To run it, build the taxonomies in a copy of that repository, then use:

```
perl -Ilib read_labels.pl labels.json now
```

`labels.json` is a list of `[barcode, "en", ingredient list]`. The result goes to `/data/now.ids.json`.

"Better" means fewer unread ingredients on that label. The lists were also compared one by one: with the two accepted fixes, every ingredient that changed became more specific, such as "dried chickpea" to "chickpea flour".
