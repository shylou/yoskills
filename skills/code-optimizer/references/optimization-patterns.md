# Optimization Patterns

Use this reference only after the required startup workflow in `SKILL.md` is complete.

## Optimization Order

1. Correctness and safety
2. Tests and verification
3. Performance bottlenecks
4. Maintainability and readability
5. Cleanup and standards

## Performance Heuristics

- Prefer algorithmic improvements before micro-optimizations.
- Reduce redundant work before adding caching.
- Avoid eager loading when streaming or lazy iteration is viable.
- Measure hotspots when the bottleneck is not obvious.

## Readability Heuristics

- Prefer semantic names over abbreviations.
- Split long functions by responsibility.
- Remove duplication before adding abstraction layers.
- Keep orchestration code shallow and helper code focused.

## Maintainability Heuristics

- Minimize hidden coupling.
- Replace magic strings and numbers with named constants only when reuse or meaning justifies it.
- Prefer explicit error types when callers need to branch on failures.
- Keep configuration at boundaries, not scattered through core logic.

## Cleanup Heuristics

- Remove dead code and commented-out code.
- Remove debug prints once no longer needed.
- Remove unused imports and stale helpers.
- Prefer targeted cleanup over broad stylistic churn.

## Security and Robustness Heuristics

- Validate untrusted inputs early.
- Avoid leaking secrets or tokens in logs.
- Prefer safe defaults over permissive fallbacks.
- Make failure modes explicit and actionable.

## Verification Heuristics

- Run the smallest relevant checks first.
- Expand to broader tests when the change surface grows.
- If verification cannot be run, document that clearly.
