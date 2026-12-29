"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorPriorityChanged
    target = EventMonitorTarget()
