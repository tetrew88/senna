"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busAccessEvents.busAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_busAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusAccessEvent
    target = BusTarget()
