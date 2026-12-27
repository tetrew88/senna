"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorTimeToLiveUpdated
    target = SystemMonitorTarget()
