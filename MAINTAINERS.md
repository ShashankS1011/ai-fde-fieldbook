# Maintaining the Fieldbook

## Review after each teaching cohort

1. Use the [teaching-pilot form](projects/inspection-pilot/customer-case/teaching-pilot.md) to collect setup friction, unclear instructions, and handoff issues. Record the commit learners used.
2. Open a GitHub issue for each recurring problem with the affected session, expected outcome, and a way to verify the fix. Keep examples synthetic and omit student or customer records.
3. Prioritize broken setup and misleading guidance before new scenarios. Use [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution workflow.
4. Update [CHANGELOG.md](CHANGELOG.md) under Unreleased for learner-visible changes. Record fixture changes alongside results that depend on them.

## Verify a release candidate

From a clean checkout of the proposed revision:

```bash
python --version
python -m unittest discover -s tests -v
python -m fde evaluate
python -m fde.pilot
```

Check that the README demo and training links work and that GitHub Actions has passed on the revision being released. Review any revised incident cards against the instructor key. Keep public examples separate from independent assessment sets, and record the exact fixture revision when publishing comparison results.

## Publish and follow releases

1. Move shipped changes from Unreleased to a dated version entry. Record the source revision and describe learner-visible changes and compatibility notes in the release notes.
2. Publish the tag and release on GitHub against the verified revision. Use a stable release link in course materials and cite the tag or commit in research artifacts.
3. Keep future proposals and reported problems in [Issues](https://github.com/araftari/ai-fde-fieldbook/issues). Readers can follow published versions from [Releases](https://github.com/araftari/ai-fde-fieldbook/releases).

## Maintenance responsibilities

The repository maintainer reviews contributions, confirms release evidence, and publishes releases. Instructors provide cohort feedback and manage unseen assessment cases. Assign an issue owner and acceptance check when committing to a fix.
