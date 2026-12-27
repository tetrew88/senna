"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorMetadataEvents.networkMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorExtraDataUpdated
    target = NetworkMonitorTarget()
