"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorEvent
    target = NetworkMonitorTarget()
