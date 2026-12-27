"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemUnlocked
    target = SystemTarget()
