"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusInactiveError
    target = BusTarget()
