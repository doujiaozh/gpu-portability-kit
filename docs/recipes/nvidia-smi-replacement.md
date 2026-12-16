# Recipe: Replace vendor-specific GPU CLI calls

Vendor CLI tools are useful for diagnostics but make code less portable.

Instead of shelling out to a vendor-specific tool in application code:

```python
# avoid hard-coded vendor CLI in core logic
```

Prefer:

- A backend-neutral capability check.
- An optional diagnostics module.
- A configuration flag that enables vendor-specific probing only when available.

Keep vendor diagnostics at the edge of the system, not in the core path.
