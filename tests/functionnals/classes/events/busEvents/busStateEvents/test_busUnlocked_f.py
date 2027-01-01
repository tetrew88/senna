"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_busUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusUnlocked
    target = BusTarget()
