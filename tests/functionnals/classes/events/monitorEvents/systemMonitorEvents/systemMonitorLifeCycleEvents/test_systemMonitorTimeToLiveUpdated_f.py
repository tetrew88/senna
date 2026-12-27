"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorTimeToLiveUpdated
    target = SystemMonitorTarget()
