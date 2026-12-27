"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorModificationDenied
    target = NetworkMonitorTarget()
