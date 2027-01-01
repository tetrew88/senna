"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusUnlockedError
    target = BusTarget()
