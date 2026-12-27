# Jittor torchvision

[English](README.md) · [Documentation](docs/index.en.md)

A **Jittor + jittor-compat** integration for the pinned **torchvision**. After installing
and enabling the Jittor front end, keep using the official API within the declared
support boundary; this repository owns the integration boundary and the evidence, and
modifies no upstream code.

## Versions and status

| Component | Pinned version |
|---|---|
| torchvision | v0.29.2 / `42603011` |
| Jittor core | 2.0.0 / `891c51320fe9` |
| jittor-compat | 2.0.0 / `891c51320fe9` |
| This adapter | 2.0.0.dev1 (development) |

**121 host tests** pass, covering pins, task scope, unique task run IDs, evidence revisions,
devices and example paths, the upstream snapshot, backends for suites and official task tests,
test selections and node IDs, runtime sources, JUnit reports and pytest outcomes.
[Packaging checks](docs/testing.en.md) verify both framework sources in the sdist
and wheel and confirm that the installed wheel can read the full `compatibility.json`.
`support/tasks.json` registers
7 **official upstream examples at the pinned commit** (paths on the [support page](docs/support.en.md)). The
[validation page](docs/validation.en.md) lists device status, source commits for torchvision and Jittor,
and blockers by suite and task. New task records include the number of devices used. Earlier runs
without a count show “unrecorded”. Five CUDA passes have no recorded Jittor commit
and are retained as historical results. See the [development guide](docs/development.en.md) for revalidation.

## Getting started

1. Build a standalone Jittor environment and enable compat as in [Quickstart](docs/quickstart.en.md).
2. [Verify the import path](docs/upstream-guide.en.md) and run the official examples
   in the upstream checkout at `42603011`.
   The task list and links are on the [support page](docs/support.en.md).
3. Once the boundary is clear, measure the common tasks as in [Benchmarks](docs/benchmarks.en.md).

## Documentation

| I want to | Entry |
|---|---|
| install and run it once | [Quickstart](docs/quickstart.en.md) |
| check whether a feature or chip is supported | [Support](docs/support.en.md) |
| see the selected configuration and its evidence | [Validation](docs/validation.en.md) |
| run the tests and see the current acceptance | [Testing](docs/testing.en.md) |
| compare latency and throughput | [Benchmarks](docs/benchmarks.en.md) |
| upgrade the adapter or create another library's | [Development](docs/development.en.md) |

## Layout

```text
jittor_torchvision/   the torchvision adapter code and the pin
upstream/             the pinned source, example inventory, official test snapshot and selections
tests/                adapter tests
examples/             the repository's minimal integration example
support/              the support declaration, task map and current evidence
tools/                tests, support-page rendering, packaging check
docs/                 user and maintainer documentation
```

Tasks point at official upstream examples; no example code is copied into this
repository. The integration code and its tests stay here. Every downstream project
keeps its own repository; general compute fixes go back to Jittor and Torch semantics
go back to compat.

[License](LICENSE.txt) · [Official torchvision](https://github.com/pytorch/vision)
