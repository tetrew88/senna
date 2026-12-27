"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStorageEvents.systemMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorStorageEvent
    target = SystemMonitorTarget()
