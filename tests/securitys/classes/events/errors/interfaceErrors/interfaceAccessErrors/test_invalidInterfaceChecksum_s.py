"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.invalidInterfaceChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidInterfaceChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidInterfaceChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidInterfaceChecksum
    target = InterfaceTarget()
