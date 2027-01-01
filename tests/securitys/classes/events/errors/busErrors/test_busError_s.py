"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusError
    target = BusTarget()
