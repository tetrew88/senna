"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorActivated
    target = NetworkMonitorTarget()
