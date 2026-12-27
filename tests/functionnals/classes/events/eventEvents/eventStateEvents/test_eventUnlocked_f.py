"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventUnlocked
    target = EventTarget()
