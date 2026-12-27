"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorCloned
    target = ProcessMonitorTarget()
