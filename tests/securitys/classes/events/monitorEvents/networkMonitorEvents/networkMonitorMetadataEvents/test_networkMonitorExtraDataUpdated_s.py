"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorMetadataEvents.networkMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorExtraDataUpdated
    target = NetworkMonitorTarget()
