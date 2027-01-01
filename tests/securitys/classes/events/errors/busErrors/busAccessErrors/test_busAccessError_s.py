"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.busAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusAccessError
    target = BusTarget()
