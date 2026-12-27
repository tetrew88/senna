"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorSaved
    target = ProcessMonitorTarget()
