"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorInitialized
    target = ProcessMonitorTarget()
