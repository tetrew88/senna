"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventTreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventTreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventTreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventTreated
    target = EventTarget()
