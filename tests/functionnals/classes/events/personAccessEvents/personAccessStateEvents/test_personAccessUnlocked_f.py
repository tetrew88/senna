"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessUnlocked
    target = PersonAccessTarget()
