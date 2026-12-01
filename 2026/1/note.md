# NOTE

I know the idea on how to solve this, which is to use a dict where the keys are the input value while the values are the counts of each keys.
After that I just need to sort it based on the values and just multiply it based on the two parts (first part: first three, second part: last three)

The only problem is that I don't really know much on how to "render" that idea to the code and so I got to googling and ask Gemini to help me "render" that idea into code.

Source:

- [take-input-from-stdin-in-python](https://www.geeksforgeeks.org/python/take-input-from-stdin-in-python/)
- [can you help me understand dict/map in python?](https://share.gemini.google/gqN4iLOi3DbO)
- [sort-python-dictionary](https://realpython.com/sort-python-dictionary/)

> **Snippet:**
> [*](https://share.gemini.google/lCrAu8wQKSIs)
>
> ```python
> sorted_map = dict(sorted(map.items(), key=lambda item: item[1], reverse=True))
> print(sorted_map)
> result = 1
> for i in range(2):
>     print(sorted_map[i])
> ```
>
> Why doesn't this work?

Note for my future self:
Understand the code with comments
