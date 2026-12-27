"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStorageEvents.systemMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorStorageEvent
    target = SystemMonitorTarget()
