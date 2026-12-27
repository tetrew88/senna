"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventDisabled
    target = EventTarget()
