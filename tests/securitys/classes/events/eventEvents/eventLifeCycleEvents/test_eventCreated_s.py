"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventCreated
    target = EventTarget()
