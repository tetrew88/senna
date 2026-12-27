"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorMetadataErrors.networkMonitorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorMetadataError
    target = NetworkMonitorTarget()
