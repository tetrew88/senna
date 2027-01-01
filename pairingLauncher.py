"""
    add a new Raspberry Pi to senna in a terminal, without copying the secret key by hand:
        - on the new Raspberry Pi: python pairingLauncher.py wait
        - on the central computer: python pairingLauncher.py add
        - all the work is done by the class HostPairingConsole
"""

"""extra import"""
import sys

"""core imports"""
from classes.networks.hostPairings.hostPairingConsole import HostPairingConsole

if __name__ == "__main__":
    sys.exit(HostPairingConsole().run(sys.argv[1:]))
