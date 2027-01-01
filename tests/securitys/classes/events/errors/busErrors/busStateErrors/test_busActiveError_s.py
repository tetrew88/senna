"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusActiveError
    target = BusTarget()
