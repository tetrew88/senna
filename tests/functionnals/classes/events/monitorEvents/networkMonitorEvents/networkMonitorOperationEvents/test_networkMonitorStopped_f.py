"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorOperationEvents.networkMonitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorStopped
    target = NetworkMonitorTarget()
