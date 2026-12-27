"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorMetadataEvents.networkMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorIdentityUpdated
    target = NetworkMonitorTarget()
