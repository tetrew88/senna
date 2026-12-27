"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventCreated
    target = EventTarget()
