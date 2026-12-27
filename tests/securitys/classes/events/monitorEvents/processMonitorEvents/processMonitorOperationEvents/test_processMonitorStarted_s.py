"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorOperationEvents.processMonitorStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorStarted
    target = ProcessMonitorTarget()
