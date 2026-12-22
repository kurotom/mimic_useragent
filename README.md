# mimic_useragent

[![PyPI version](https://img.shields.io/pypi/v/mimic_useragent)](https://pypi.org/project/mimic_useragent/)
[![Python](https://img.shields.io/pypi/pyversions/mimic_useragent)](https://pypi.org/project/mimic_useragent/)

Generates random or static user agents, allows filtering the minimum browser version.

* Firefox
* Chrome
* Opera
* Safari


# Usage

```python
>>> from mimic_useragent import MimicUserAgent
>>> m = MimicUserAgent()
>>> m.firefox()
'Mozilla/5.0 (Windows NT 6.3; x86; rv:162.0) Gecko/20100101 Firefox/162.0'
>>> m.firefox(min_version=150)
'Mozilla/5.0 (Windows NT 10.0; x86; rv:162.0) Gecko/20100101 Firefox/162.0'
>>>
>>> m.chrome()
'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137 Safari/537.36'
>>> m.chrome(min_version=150)
'Mozilla/5.0 (Windows NT 10.0; x86) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155 Safari/537.36'
>>>
>>> m.opera()
'Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/93 Safari/537.36 OPR/79'
>>> m.opera(min_version=140)
'Mozilla/5.0 (Windows NT 10.0; x86) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159 Safari/537.36 OPR/142'
>>>
>>> m.safari()
'Mozilla/5.0 (Macintosh; Intel Mac OS X 11_7_11) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/1.1 Safari/605.1.15'
>>> m.safari(min_version=27)
'Mozilla/5.0 (Macintosh; Intel Mac OS X 15_8_3) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/27 Safari/605.1.15'
>>>
```

* Using `seed`.

```python
>>> m = MimicUserAgent(seed=10)
>>> m.firefox()
'Mozilla/5.0 (Windows NT 11.0; WOW64; rv:143.0) Gecko/20100101 Firefox/143.0'
>>> m.firefox()
'Mozilla/5.0 (Windows NT 11.0; WOW64; rv:143.0) Gecko/20100101 Firefox/143.0'
>>>
>>> m.firefox(min_version=150)
'Mozilla/5.0 (Windows NT 11.0; WOW64; rv:159.0) Gecko/20100101 Firefox/159.0'
>>> m.firefox(min_version=150)
'Mozilla/5.0 (Windows NT 11.0; WOW64; rv:159.0) Gecko/20100101 Firefox/159.0'
```


# Tests

```python
python -m unittest
```
