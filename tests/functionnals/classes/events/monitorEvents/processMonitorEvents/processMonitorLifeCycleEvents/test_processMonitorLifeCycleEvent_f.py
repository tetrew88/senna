"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorLifeCycleEvent
    target = ProcessMonitorTarget()
