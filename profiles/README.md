# Profiles of OKSM / ОКСМ

Profiles contain territory-, country- or industry-specific extensions of the universal OKSM core: regulations, classifiers, domains, pilots and links to implementations. They are maintained in separate repositories so that the core stays territory-agnostic.

## Known profiles

| Profile | Territory / metaproject | Repository |
| --- | --- | --- |
| **OMSK-MEA** (`omsk-mea`) | Omsk and Omsk Oblast, metaproject «Омск — столица мира» | [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk) → [`profiles/omsk/`](https://github.com/teknokomo/oksm-omsk/tree/main/profiles/omsk) |

## Validation

```bash
# validate an external profile with the OKSM validator
python3 validators/validate.py profile ../oksm-omsk/profiles/omsk

# validate a profile together with its implementation
python3 validators/validate.py project ../oksm-omsk/omsk-meta-core --profile ../oksm-omsk/profiles/omsk
```

A profile must declare the compatible core version range (`standard: ">=x.y.z <a.b.c"`), its own version, territory, language, status and references to its implementation/compliance layer.
