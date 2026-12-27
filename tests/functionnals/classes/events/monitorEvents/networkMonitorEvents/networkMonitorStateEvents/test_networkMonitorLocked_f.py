"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorLocked
    target = NetworkMonitorTarget()
