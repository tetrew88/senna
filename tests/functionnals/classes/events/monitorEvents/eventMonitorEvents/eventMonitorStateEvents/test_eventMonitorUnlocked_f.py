"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorUnlocked
    target = EventMonitorTarget()
