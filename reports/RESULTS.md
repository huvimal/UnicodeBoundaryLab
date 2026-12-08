# UnicodeBoundaryLab — measured local run

Authored Unicode normalization/token-boundary counterexamples using Python Unicode data. Not language identification, grapheme segmentation or a universal spoofing filter.

## Results

```json
{
  "cases": [
    {
      "case": "fullwidth",
      "input_codepoints": [
        7,
        7
      ],
      "nfkc_equal": true,
      "word_tokens_equal": true
    },
    {
      "case": "combining",
      "input_codepoints": [
        5,
        4
      ],
      "nfkc_equal": true,
      "word_tokens_equal": true
    },
    {
      "case": "zero_width",
      "input_codepoints": [
        9,
        8
      ],
      "nfkc_equal": false,
      "word_tokens_equal": false
    },
    {
      "case": "confusable",
      "input_codepoints": [
        8,
        8
      ],
      "nfkc_equal": false,
      "word_tokens_equal": false
    },
    {
      "case": "circled",
      "input_codepoints": [
        1,
        1
      ],
      "nfkc_equal": true,
      "word_tokens_equal": true
    }
  ],
  "checks": [
    "Width and canonical combining variations normalize",
    "Cyrillic confusable is not silently equated"
  ],
  "scope": "Authored Unicode normalization/token-boundary counterexamples using Python Unicode data. Not language identification, grapheme segmentation or a universal spoofing filter."
}
```

Local experiment assertions passed. This does not establish production readiness or performance on real customer data. Source fingerprints and dependency versions are in results.json.
