"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorTimeToLiveUpdated
    target = ProcessMonitorTarget()
