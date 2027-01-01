"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_busStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusStateEvent
    target = BusTarget()
