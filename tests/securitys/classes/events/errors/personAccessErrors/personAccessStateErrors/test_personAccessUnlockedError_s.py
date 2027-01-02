"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessUnlockedError
    target = PersonAccessTarget()
