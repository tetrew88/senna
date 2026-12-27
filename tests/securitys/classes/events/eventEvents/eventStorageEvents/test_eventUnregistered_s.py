"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventUnregistered
    target = EventTarget()
