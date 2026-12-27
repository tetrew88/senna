"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorAccessEvents.networkMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorAccessEvent
    target = NetworkMonitorTarget()
