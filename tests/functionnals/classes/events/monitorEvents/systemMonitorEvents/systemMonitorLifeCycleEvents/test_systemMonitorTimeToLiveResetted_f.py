"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorLifeCycleEvents.systemMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorTimeToLiveResetted
    target = SystemMonitorTarget()
