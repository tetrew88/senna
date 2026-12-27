"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStorageEvents.systemMonitorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorUnregistered
    target = SystemMonitorTarget()
