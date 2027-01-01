"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusReadOnlyError
    target = BusTarget()
