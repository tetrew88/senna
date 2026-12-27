"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStorageEvents.networkMonitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorSaved
    target = NetworkMonitorTarget()
