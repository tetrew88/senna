"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorExpired
    target = ProcessMonitorTarget()
