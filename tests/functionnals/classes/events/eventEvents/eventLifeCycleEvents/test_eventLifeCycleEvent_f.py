"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventLifeCycleEvent
    target = EventTarget()
