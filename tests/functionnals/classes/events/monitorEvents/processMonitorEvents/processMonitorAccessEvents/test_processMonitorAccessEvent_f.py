"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorAccessEvents.processMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorAccessEvent
    target = ProcessMonitorTarget()
