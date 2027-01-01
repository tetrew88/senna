"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusLockedError
    target = BusTarget()
