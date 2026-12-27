"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorExpired
    target = ProcessMonitorTarget()
