"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorCreated
    target = SystemMonitorTarget()
