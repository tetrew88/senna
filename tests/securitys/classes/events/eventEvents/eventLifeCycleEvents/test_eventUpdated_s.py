"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventUpdated
    target = EventTarget()
