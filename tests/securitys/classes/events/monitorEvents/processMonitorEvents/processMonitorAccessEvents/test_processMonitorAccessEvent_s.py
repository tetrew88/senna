"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorAccessEvents.processMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorAccessEvent
    target = ProcessMonitorTarget()
