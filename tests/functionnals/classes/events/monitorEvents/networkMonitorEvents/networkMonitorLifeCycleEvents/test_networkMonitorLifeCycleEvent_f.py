"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorLifeCycleEvent
    target = NetworkMonitorTarget()
