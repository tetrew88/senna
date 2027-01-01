"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.busAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusAccessError
    target = BusTarget()
