"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostUnlocked
    target = SennaHostTarget()
