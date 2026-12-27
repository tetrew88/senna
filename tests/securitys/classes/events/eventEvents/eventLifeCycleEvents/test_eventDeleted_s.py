"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventDeleted
    target = EventTarget()
