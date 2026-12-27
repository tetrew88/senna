"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventActivated
    target = EventTarget()
