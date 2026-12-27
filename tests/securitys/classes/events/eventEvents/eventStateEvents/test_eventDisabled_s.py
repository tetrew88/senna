"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventDisabled
    target = EventTarget()
