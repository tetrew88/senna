"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorOperationEvents.networkMonitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorStarted
    target = NetworkMonitorTarget()
