"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorTimeToLiveResetted
    target = NetworkMonitorTarget()
