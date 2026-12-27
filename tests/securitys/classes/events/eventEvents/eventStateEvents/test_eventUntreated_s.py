"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventUntreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventUntreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventUntreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventUntreated
    target = EventTarget()
