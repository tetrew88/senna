"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.failedCheckBusChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBusChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBusChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBusChecksum
    target = BusTarget()
