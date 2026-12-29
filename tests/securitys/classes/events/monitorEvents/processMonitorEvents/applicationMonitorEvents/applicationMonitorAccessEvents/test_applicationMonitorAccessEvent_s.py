"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorAccessEvents.applicationMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorAccessEvent
    target = ApplicationMonitorTarget()
