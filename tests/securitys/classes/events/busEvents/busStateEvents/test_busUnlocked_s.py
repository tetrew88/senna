"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_busUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusUnlocked
    target = BusTarget()
