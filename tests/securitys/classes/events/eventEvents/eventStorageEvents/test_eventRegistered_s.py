"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStorageEvents.eventRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventRegistered
    target = EventTarget()
