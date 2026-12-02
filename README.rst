> 🚀 **free trading signals — daily picks** — [start here](https://194-242-56-10.sslip.io/m/gh)

# pyca/cryptography

[![Latest Version](https://img.shields.io/pypi/v/cryptography.svg)](https://pypi.org/project/cryptography/)
[![Latest Docs](https://readthedocs.org/projects/cryptography/badge/?version=latest)](https://cryptography.io)
[![](https://github.com/pyca/cryptography/actions/workflows/ci.yml/badge.svg)](https://github.com/pyca/cryptography/actions/workflows/ci.yml?query=branch%3Amain)

The `cryptography` package provides cryptographic recipes and primitives to Python developers. Our goal is for it to be your "cryptographic standard library". It supports Python 3.9+ and PyPy3 7.3.11+.

`cryptography` includes both high-level recipes and low-level interfaces to common cryptographic algorithms, including symmetric ciphers, message digests, and key derivation functions. For example, here's how to encrypt something with `cryptography`'s high-level symmetric encryption recipe:

```pycon
>>> from cryptography.fernet import Fernet
>>> # Put this somewhere safe!
>>> key = Fernet.generate_key()
>>> f = Fernet(key)
>>> token = f.encrypt(b"A really secret message. Not for prying eyes.")
>>> token
b'...'
>>> f.decrypt(token)
b'A really secret message. Not for prying eyes.'
```

You can find more information in the [documentation](https://cryptography.io/).

You can install `cryptography` with:

```console
$ pip install cryptography
```

For full details, see [the installation documentation](https://cryptography.io/en/latest/installation/).

## Discussion

If you run into bugs, you can file them in our [issue tracker](https://github.com/pyca/cryptography/issues).

We maintain a [cryptography-dev](https://mail.python.org/mailman/listinfo/cryptography-dev) mailing list for development discussion.

You can also join `#pyca` on `irc.libera.chat` to ask questions or get involved.

## Security

Need to report a security issue? Please consult our [security reporting](https://cryptography.io/en/latest/security/) documentation.

---

**📡 free trading signals — daily picks** → https://194-242-56-10.sslip.io/m/gh
