"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_busStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusStateChanged
    target = BusTarget()
