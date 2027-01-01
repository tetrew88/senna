"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusLockedError
    target = BusTarget()
