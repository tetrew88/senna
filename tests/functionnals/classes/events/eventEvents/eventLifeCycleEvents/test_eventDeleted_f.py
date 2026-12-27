"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventDeleted import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventDeleted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventDeleted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventDeleted
    target = EventTarget()
