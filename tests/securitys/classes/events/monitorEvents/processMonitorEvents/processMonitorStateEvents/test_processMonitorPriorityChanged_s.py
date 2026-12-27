"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorPriorityChanged
    target = ProcessMonitorTarget()
