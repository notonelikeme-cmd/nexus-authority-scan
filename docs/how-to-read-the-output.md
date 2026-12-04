# How to read the scanner's output

The scanner lists functions in a verified contract whose names suggest control over money or the contract itself: mint, burn, freeze, blacklist, pause, fees, upgrades, withdrawals and ownership changes. For each one it shows the modifier that guards it.

## Reading a line

```
upgradeTo    ifAdmin    FiatTokenProxy.sol
```

- **Function name:** the function the contract exposes.
- **Guard:** the modifier or check that runs before the function body. `onlyOwner` and `onlyRole` mean only the owner or a role holder can call it. `ifAdmin` means only the proxy admin can call it.
- **NO MODIFIER: check body:** the function has no modifier. It may still check the caller inside the body, so read it.

## What the output does not tell you

- Whether the guard is correct. A modifier can be the wrong one, or the role can be granted to the wrong address.
- What the owner can actually do with the function. Fee size and mint limits sit in the body.
- Anything on chain: the current owner, holder concentration, or whether the contract is paused.

## Proxies

A proxy's verified source covers only the proxy. Scan the implementation address too, since the real logic sits there.

## Next step

The scanner is a starting point. A person still has to read each flagged function. If you want a full review, see the published pricing at https://nexustrinity.io/services, or run the free check at https://nexustrinity.io/check.

Nexus Trinity is an independent smart-contract security practice. This scanner is free to use under the MIT licence.
