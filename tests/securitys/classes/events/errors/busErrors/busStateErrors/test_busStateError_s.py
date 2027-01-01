"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusStateError
    target = BusTarget()
