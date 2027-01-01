"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusReadOnlyError
    target = BusTarget()
