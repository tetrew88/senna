"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_busLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusLocked
    target = BusTarget()
