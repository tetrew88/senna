"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusInactiveError
    target = BusTarget()
