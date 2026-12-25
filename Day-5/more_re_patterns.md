# Python RegEx Notes

## Metacharacters

| Character | Description | Example |
| :--- | :--- | :--- |
| `[]` | A set of characters | `"[a-m]"` |
| `\` | Signals a special sequence (or escapes special characters) | `"\d"` |
| `.` | Any character (except newline character) | `"he..o"` |
| `^` | Starts with | `"^hello"` |
| `$` | Ends with | `"planet$"` |
| `*` | Zero or more occurrences | `"he.*o"` |
| `+` | One or more occurrences | `"he.+o"` |
| `?` | Zero or one occurrences | `"he.?o"` |
| `{}` | Exactly the specified number of occurrences | `"he.{2}o"` |
| `\|` | Either or | `"falls\|stays"` |
| `()` | Capture and group | `"(a\|b)"` |

---

## Special Sequences

| Character | Description | Example |
| :--- | :--- | :--- |
| `\A` | Returns a match if the specified characters are at the beginning of the string | `"\AThe"` |
| `\b` | Returns a match where the specified characters are at the beginning or at the end of a word | `r"\bain"` / `r"ain\b"` |
| `\B` | Returns a match where the specified characters are present, but NOT at the beginning or end of a word | `r"\Bain"` / `r"ain\B"` |
| `\d` | Returns a match where the string contains digits (numbers from 0-9) | `"\d"` |
| `\D` | Returns a match where the string DOES NOT contain digits | `"\D"` |
| `\s` | Returns a match where the string contains a white space character | `"\s"` |
| `\S` | Returns a match where the string DOES NOT contain a white space character | `"\S"` |
| `\w` | Returns a match where the string contains any word characters (a-Z, 0-9, and `_`) | `"\w"` |
| `\W` | Returns a match where the string DOES NOT contain any word characters | `"\W"` |
| `\Z` | Returns a match if the specified characters are at the end of the string | `"Spain\Z"` |

---

## Sets

| Character | Description | Example |
| :--- | :--- | :--- |
| `[arn]` | Returns a match where one of the specified characters (`a`, `r`, or `n`) is present | `"[arn]"` |
| `[a-n]` | Returns a match for any lower case character, alphabetically between `a` and `n` | `"[a-n]"` |
| `[^arn]` | Returns a match for any character EXCEPT `a`, `r`, and `n` | `"[^arn]"` |
| `[0123]` | Returns a match where any of the specified digits (`0`, `1`, `2`, or `3`) are present | `"[0123]"` |
| `[0-9]` | Returns a match for any digit between `0` and `9` | `"[0-9]"` |
| `[0-5][0-9]` | Returns a match for any two-digit numbers from `00` to `59` | `"[0-5][0-9]"` |
| `[a-zA-Z]` | Returns a match for any character alphabetically between `a` and `z`, lower case OR upper case | `"[a-zA-Z]"` |
| `[+]` | Matches any `+` character in the string (`+`, `*`, `.`, `\|`, `()`, `$`, `{}` have no special meaning inside sets) | `"[+]"` |
