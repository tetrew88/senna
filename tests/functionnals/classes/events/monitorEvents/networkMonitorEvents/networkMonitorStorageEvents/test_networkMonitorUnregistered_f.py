"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStorageEvents.networkMonitorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorUnregistered
    target = NetworkMonitorTarget()
