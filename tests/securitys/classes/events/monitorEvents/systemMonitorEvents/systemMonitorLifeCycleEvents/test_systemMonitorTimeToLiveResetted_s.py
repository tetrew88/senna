"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorTimeToLiveResetted
    target = SystemMonitorTarget()
