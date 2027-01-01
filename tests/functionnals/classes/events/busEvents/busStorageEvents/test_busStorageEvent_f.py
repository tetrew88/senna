"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_busStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusStorageEvent
    target = BusTarget()
