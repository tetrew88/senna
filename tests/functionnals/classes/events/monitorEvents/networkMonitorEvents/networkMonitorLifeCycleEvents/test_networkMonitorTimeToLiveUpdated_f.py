"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorTimeToLiveUpdated
    target = NetworkMonitorTarget()
