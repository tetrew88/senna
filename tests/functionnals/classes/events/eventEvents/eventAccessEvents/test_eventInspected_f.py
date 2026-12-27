"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventInspected
    target = EventTarget()
