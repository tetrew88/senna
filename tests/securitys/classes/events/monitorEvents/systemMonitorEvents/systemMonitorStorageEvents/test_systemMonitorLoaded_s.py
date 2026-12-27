"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStorageEvents.systemMonitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorLoaded
    target = SystemMonitorTarget()
