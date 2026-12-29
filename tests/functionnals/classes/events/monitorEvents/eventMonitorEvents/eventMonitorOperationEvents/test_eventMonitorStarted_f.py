"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorOperationEvents.eventMonitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorStarted
    target = EventMonitorTarget()
