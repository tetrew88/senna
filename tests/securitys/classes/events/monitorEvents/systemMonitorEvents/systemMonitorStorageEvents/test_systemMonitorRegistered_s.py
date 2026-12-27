"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStorageEvents.systemMonitorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorRegistered
    target = SystemMonitorTarget()
