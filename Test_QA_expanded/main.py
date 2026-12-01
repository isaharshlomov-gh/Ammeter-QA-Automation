
"""Start all configured ammeter emulators and execute the QA test suite."""

import argparse
import threading
import time

from Ammeters.Circutor_Ammeter import CircutorAmmeter
from Ammeters.Entes_Ammeter import EntesAmmeter
from Ammeters.Greenlee_Ammeter import GreenleeAmmeter
from Ammeters.client import request_current_from_ammeter
from src.testing.test_framework import AmmeterTestFramework
from src.utils.config import load_config


EMULATOR_CLASSES = {
    "greenlee": GreenleeAmmeter,
    "entes": EntesAmmeter,
    "circutor": CircutorAmmeter,
}


def get_emulator_settings(config):
    """Read and validate emulator settings from YAML."""
    settings = []

    for name, emulator_class in EMULATOR_CLASSES.items():
        device = config.get("ammeters", {}).get(name)

        if not isinstance(device, dict):
            raise ValueError(f"Missing configuration for ammeter: {name}")

        host = device.get("host", "127.0.0.1")
        port = device.get("port")
        command = device.get("command")

        if not isinstance(port, int) or not 1 <= port <= 65535:
            raise ValueError(f"Invalid port configured for {name}: {port}")

        if not isinstance(host, str) or not host.strip():
            raise ValueError(f"Invalid host configured for {name}")

        if not isinstance(command, str) or not command.strip():
            raise ValueError(f"Invalid command configured for {name}")

        settings.append({
            "name": name,
            "class": emulator_class,
            "host": host,
            "port": port,
            "command": command,
        })

    ports = [item["port"] for item in settings]
    if len(ports) != len(set(ports)):
        raise ValueError("Each ammeter emulator must use a unique port")

    return settings


def start_emulators(settings):
    """Start all configured emulators on independent threads."""
    instances = []
    threads = []

    for device in settings:
        emulator = device["class"](
            device["port"],
            host=device["host"],
        )

        thread = threading.Thread(
            target=emulator.start_server,
            name=f"{device['name']}-server",
            daemon=True,
        )

        thread.start()
        instances.append(emulator)
        threads.append(thread)

    return instances, threads


def wait_until_ready(settings, timeout_seconds=5.0):
    """Wait until every configured emulator accepts a measurement request."""
    deadline = time.monotonic() + timeout_seconds

    for device in settings:
        while True:
            try:
                request_current_from_ammeter(
                    port=device["port"],
                    host=device["host"],
                    command=device["command"],
                    timeout=0.5,
                )
                print(
                    f"{device['name']} is ready at "
                    f"{device['host']}:{device['port']}"
                )
                break

            except Exception as exc:
                if time.monotonic() >= deadline:
                    raise RuntimeError(
                        f"{device['name']} emulator did not start at "
                        f"{device['host']}:{device['port']}: {exc}"
                    ) from exc

                time.sleep(0.1)


def main():
    parser = argparse.ArgumentParser(
        description="Ammeter emulator and QA test runner"
    )

    parser.add_argument(
        "--serve-only",
        action="store_true",
        help="Start emulators without running QA tests",
    )

    parser.add_argument(
        "--config",
        default="config/config.yaml",
        help="Path to YAML configuration",
    )

    args = parser.parse_args()

    config = load_config(args.config)
    settings = get_emulator_settings(config)

    instances = []
    threads = []

    try:
        instances, threads = start_emulators(settings)
        wait_until_ready(settings)

        print("\nAll ammeter emulators are ready.")

        if args.serve_only:
            print("Press Ctrl+C to stop the emulators.")
            while True:
                time.sleep(1)

        framework = AmmeterTestFramework(args.config)

        results = [
            framework.run_test(device["name"])
            for device in settings
        ]

        print("\nTest summary")

        for result in results:
            stats = result["statistics"]
            print(
                f"{result['ammeter_type']}: "
                f"{result['metadata']['successful_measurements']} samples, "
                f"mean={stats['mean']}, "
                f"stddev={stats['standard_deviation']}"
            )

        print("\nComparison:")
        print(framework.compare_results(results)["interpretation"])

    except KeyboardInterrupt:
        print("\nStopping emulators...")

    finally:
        for emulator in instances:
            emulator.stop()

        for thread in threads:
            thread.join(timeout=2.0)


if __name__ == "__main__":
    main()
