"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceAccessErrors.failedCheckInterfaceChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckInterfaceChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckInterfaceChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckInterfaceChecksum
    target = InterfaceTarget()
