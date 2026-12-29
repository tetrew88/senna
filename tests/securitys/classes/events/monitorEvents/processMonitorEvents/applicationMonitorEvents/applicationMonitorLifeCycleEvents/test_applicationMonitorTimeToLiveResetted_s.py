"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorTimeToLiveResetted
    target = ApplicationMonitorTarget()
