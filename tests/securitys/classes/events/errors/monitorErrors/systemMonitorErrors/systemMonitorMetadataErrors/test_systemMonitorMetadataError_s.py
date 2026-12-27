"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorMetadataErrors.systemMonitorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorMetadataError
    target = SystemMonitorTarget()
