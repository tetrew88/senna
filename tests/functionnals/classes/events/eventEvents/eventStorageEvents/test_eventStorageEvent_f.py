"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventStorageEvent
    target = EventTarget()
