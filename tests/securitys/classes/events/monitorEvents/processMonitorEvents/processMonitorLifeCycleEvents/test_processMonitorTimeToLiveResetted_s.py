"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorTimeToLiveResetted
    target = ProcessMonitorTarget()
