"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorOperationEvents.eventMonitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorStopped
    target = EventMonitorTarget()
