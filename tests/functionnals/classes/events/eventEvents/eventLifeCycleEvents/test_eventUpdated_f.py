"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventUpdated
    target = EventTarget()
