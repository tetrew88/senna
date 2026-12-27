"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStorageEvents.networkMonitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorLoaded
    target = NetworkMonitorTarget()
