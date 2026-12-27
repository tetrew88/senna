"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventInitialized
    target = EventTarget()
