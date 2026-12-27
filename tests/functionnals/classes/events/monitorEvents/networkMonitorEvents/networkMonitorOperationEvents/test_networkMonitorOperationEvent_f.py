"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorOperationEvents.networkMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorOperationEvent
    target = NetworkMonitorTarget()
