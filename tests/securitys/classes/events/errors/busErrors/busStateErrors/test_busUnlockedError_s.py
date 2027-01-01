"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusUnlockedError
    target = BusTarget()
