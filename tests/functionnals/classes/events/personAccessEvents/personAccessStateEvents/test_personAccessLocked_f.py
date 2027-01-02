"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessLocked
    target = PersonAccessTarget()
