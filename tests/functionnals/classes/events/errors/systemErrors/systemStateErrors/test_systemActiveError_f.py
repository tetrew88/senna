"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemActiveError
    target = SystemTarget()
