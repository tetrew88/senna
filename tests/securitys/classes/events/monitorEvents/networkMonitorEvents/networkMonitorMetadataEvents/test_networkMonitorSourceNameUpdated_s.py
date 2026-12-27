"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorMetadataEvents.networkMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorSourceNameUpdated
    target = NetworkMonitorTarget()
