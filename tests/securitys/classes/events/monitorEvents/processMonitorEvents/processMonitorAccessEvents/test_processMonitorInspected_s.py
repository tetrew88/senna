"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorAccessEvents.processMonitorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorInspected
    target = ProcessMonitorTarget()
