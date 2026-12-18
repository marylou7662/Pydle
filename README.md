# 🎨 Pydle
Some solutions for [pydle.net](https://pydle.net) :)

## 🛠️ How do I do it?
### My usual approach

I started with `if-else` conditions to assign colours to specific cells.

```python
for i in range(25):
    pydle(
        i % 5,
        i // 5,
        "",
        "colour1" if i == x else
        "colour2" if i in [x, y, z] else
        "colour3"
    )
```

### My updated approach

I learned that I can use boolean expressions and `or` to make my code shorter.

```python
for i in range(25):
    pydle(
        i % 5,
        i // 5,
        "special" * (i == x) or "",
        "colour1" * (i in [x, y, z]) or
        "colour2"
    )
```

---

## 💡 What did I learn?

- **Default colour:** Black is the default colour (`"0"` or `""`), so I don't always need to specify it.
- **`or` instead of `else`:** I can use `or` to select the first non-empty string.
- **Boolean multiplication:** Instead of writing `if` conditions, I can multiply strings by boolean expressions.
  - `"red" * True` → `"red"`
  - `"red" * False` → `""`
- **Multiple positions:** I can use `in` to check several positions at once.
  - `i in [1, 3, 5]`
- **Shorter code:** Combining these techniques helps me reduce the number of characters in my solutions.

