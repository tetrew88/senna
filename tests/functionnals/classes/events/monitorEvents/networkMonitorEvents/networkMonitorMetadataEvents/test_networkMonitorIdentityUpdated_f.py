"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorMetadataEvents.networkMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorIdentityUpdated
    target = NetworkMonitorTarget()
