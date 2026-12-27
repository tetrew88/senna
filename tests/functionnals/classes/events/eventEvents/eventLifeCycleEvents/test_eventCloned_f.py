"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventCloned
    target = EventTarget()
