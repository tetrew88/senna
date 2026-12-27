"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventStateChanged
    target = EventTarget()
