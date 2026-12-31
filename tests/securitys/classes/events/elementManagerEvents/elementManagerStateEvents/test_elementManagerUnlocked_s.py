"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerUnlocked
    target = ElementManagerTarget()