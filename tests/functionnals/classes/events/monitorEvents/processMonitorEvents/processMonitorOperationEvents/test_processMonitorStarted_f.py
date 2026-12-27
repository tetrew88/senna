"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorOperationEvents.processMonitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorStarted
    target = ProcessMonitorTarget()
