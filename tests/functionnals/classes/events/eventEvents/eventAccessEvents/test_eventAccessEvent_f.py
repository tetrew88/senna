"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventAccessEvent
    target = EventTarget()
