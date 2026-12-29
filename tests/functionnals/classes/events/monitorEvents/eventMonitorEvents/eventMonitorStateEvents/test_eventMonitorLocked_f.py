"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorLocked
    target = EventMonitorTarget()
