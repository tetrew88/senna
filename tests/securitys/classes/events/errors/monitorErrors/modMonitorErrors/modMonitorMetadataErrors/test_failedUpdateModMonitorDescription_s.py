"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorMetadataErrors.failedUpdateModMonitorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateModMonitorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateModMonitorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateModMonitorDescription
    target = ModMonitorTarget()
