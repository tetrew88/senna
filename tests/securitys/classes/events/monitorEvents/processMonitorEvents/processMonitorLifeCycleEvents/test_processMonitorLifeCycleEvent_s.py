"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorLifeCycleEvent
    target = ProcessMonitorTarget()
