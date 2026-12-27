"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorEvent
    target = SystemMonitorTarget()
