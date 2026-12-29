"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorExpired
    target = EventMonitorTarget()
