"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorOperationEvents.processMonitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorStopped
    target = ProcessMonitorTarget()
