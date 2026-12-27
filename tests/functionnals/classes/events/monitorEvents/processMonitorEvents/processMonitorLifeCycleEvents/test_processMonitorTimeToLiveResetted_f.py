"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorLifeCycleEvents.processMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorTimeToLiveResetted
    target = ProcessMonitorTarget()
