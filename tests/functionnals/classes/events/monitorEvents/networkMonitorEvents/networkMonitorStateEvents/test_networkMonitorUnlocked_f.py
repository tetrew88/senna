"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorUnlocked
    target = NetworkMonitorTarget()
