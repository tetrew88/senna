"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorOperationEvents.processMonitorStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorStopped
    target = ProcessMonitorTarget()
