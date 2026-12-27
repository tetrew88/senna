"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorUpdated
    target = SystemMonitorTarget()
