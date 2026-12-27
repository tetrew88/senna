"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemLockedError
    target = SystemTarget()
