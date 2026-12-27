"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventLocked
    target = EventTarget()
