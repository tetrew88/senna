"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorMetadataErrors.failedUpdateMonitorExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMonitorExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMonitorExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMonitorExtraData
    target = MonitorTarget()
