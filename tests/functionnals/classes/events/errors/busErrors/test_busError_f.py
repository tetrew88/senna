"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusError
    target = BusTarget()
