"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorAccessEvents.networkMonitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorInspected
    target = NetworkMonitorTarget()
