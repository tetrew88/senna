"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonUnlockedError
    target = PersonTarget()
