"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorTimeToLiveResetted
    target = NetworkMonitorTarget()
