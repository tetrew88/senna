"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusActiveError
    target = BusTarget()
