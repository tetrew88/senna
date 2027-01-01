"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.invalidBusChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidBusChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidBusChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidBusChecksum
    target = BusTarget()
