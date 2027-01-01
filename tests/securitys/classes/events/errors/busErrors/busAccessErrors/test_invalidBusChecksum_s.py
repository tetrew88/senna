"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.invalidBusChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidBusChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidBusChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidBusChecksum
    target = BusTarget()
