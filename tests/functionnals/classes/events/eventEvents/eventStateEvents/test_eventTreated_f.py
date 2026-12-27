"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventTreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventTreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventTreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventTreated
    target = EventTarget()
