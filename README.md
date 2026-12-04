# nexus-authority-scan

A free, read-only check of which functions in a verified smart contract can
mint, burn, freeze, blacklist, pause, change fees or upgrade the contract, and
what guards each one. It reads verified source from Sourcify. No API key.

```
python3 scan.py <chain_id> <0xcontract_address>
python3 scan.py 1 0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48
```

It does not check on-chain state, holder concentration, or economic risk,
and it is not a security verdict. A person still needs to read the flagged
functions.

Want a full review of the contracts you use? See the published pricing at
https://nexustrinity.io/services. The free web version is at
https://nexustrinity.io/check.

Need sanctions screening for a wallet or counterparty? Free OFAC and UK checks
are at https://nexustrinity.io/screen and https://nexustrinity.io/sanctions-check.
The same screening is available by API: https://nexustrinity.io/api-docs.

See docs/products.md for the services and their published prices.

New to the output? Read docs/how-to-read-the-output.md.

Built by Nexus Trinity, an independent smart-contract security practice (https://nexustrinity.io).

Run the tests with `python3 -m unittest test_scan -v`.

MIT licence.

## Proxies

A proxy contract's verified source covers only the proxy. Its real logic is in
an implementation contract. For an upgradeable contract, scan the implementation
address too. The output lists the modifier that guards each function, such as
`ifAdmin` or `onlyOwner`. A function marked `NO MODIFIER: check body` needs a
manual read.
