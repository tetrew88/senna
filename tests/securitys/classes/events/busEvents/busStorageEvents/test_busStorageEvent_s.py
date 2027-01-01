"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_busStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusStorageEvent
    target = BusTarget()
