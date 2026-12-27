"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorInitialized
    target = ProcessMonitorTarget()
