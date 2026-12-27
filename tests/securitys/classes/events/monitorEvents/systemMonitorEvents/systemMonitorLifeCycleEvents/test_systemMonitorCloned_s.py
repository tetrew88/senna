"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorCloned
    target = SystemMonitorTarget()
