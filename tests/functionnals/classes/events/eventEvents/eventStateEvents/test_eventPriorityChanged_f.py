"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventPriorityChanged
    target = EventTarget()
