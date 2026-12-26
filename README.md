# python-goof

A small product catalog on Django, for the auto-heal demo. **Its dependencies are old on purpose and have known vulnerabilities.** Don't use it for anything else.

```bash
docker build -t python-goof . && docker run --rm -p 127.0.0.1:8080:8080 python-goof
curl http://localhost:8080/products
```
