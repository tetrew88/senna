"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessLocked
    target = PersonAccessTarget()
