"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busOperationEvents.busOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_busOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusOperationEvent
    target = BusTarget()
