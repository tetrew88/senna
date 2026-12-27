"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorPriorityChanged
    target = NetworkMonitorTarget()
