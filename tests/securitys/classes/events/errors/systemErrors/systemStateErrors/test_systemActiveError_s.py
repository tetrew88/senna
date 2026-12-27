"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemActiveError
    target = SystemTarget()
