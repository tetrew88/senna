"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventPriorityChanged
    target = EventTarget()
