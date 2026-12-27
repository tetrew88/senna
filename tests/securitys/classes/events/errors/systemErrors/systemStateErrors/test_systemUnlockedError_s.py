"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemUnlockedError
    target = SystemTarget()
