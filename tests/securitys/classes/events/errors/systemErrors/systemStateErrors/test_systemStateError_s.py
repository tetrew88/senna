"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStateError
    target = SystemTarget()
