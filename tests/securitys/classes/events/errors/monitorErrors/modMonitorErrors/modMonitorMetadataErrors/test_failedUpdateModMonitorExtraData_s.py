"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorMetadataErrors.failedUpdateModMonitorExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateModMonitorExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateModMonitorExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateModMonitorExtraData
    target = ModMonitorTarget()
