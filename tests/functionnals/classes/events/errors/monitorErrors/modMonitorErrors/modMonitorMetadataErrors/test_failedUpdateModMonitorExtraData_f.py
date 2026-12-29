"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorMetadataErrors.failedUpdateModMonitorExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateModMonitorExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateModMonitorExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateModMonitorExtraData
    target = ModMonitorTarget()
