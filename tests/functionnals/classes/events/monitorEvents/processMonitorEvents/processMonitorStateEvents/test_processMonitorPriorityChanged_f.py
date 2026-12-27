"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStateEvents.processMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorPriorityChanged
    target = ProcessMonitorTarget()
