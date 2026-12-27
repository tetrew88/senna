"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventExpired
    target = EventTarget()
