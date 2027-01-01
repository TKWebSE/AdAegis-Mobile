"""Build the finite offline exercise using the existing reference implementation."""
import itertools
from pathlib import Path
import sys
from tools.rules import dns_decision


def generate():
    samples = ["img.ads.example", "safe.ads.example", "notads.example", "video.example"]
    for enabled, exception, manual in itertools.product([False, True], repeat=3):
        blocked = ["ads.example"] + (["video.example"] if manual else [])
        allowed = ["safe.ads.example"] if exception else []
        def decide(host):
            return dns_decision(host, enabled=enabled, blocked=blocked, allowed=allowed)
        answers = [decide(host) for host in samples]
        assert answers == ["block" if flag else "allow" for flag in
                           (enabled, enabled and not exception, False, enabled and manual)]
        yield "\t".join(answers)


if __name__ == "__main__":
    Path(sys.argv[1]).write_text("\n".join(generate()) + "\n", encoding="ascii")
