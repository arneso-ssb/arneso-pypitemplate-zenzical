"""Command-line interface."""

import click


@click.command()
@click.version_option()
def main() -> None:
    """SSB Pypitemplate Zensical."""


if __name__ == "__main__":
    main(prog_name="ssb-pypitemplate-zensical")  # pragma: no cover
