"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorStorageEvents.processMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorStorageEvent
    target = ProcessMonitorTarget()
