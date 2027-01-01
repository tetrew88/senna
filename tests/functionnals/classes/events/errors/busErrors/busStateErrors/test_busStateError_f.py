"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusStateError
    target = BusTarget()
