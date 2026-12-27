"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStorageEvents.networkMonitorRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorRegistered
    target = NetworkMonitorTarget()
