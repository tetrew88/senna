"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventUntreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventUntreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventUntreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventUntreated
    target = EventTarget()
