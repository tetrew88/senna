"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonUnlocked
    target = PersonTarget()
