"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorMetadataErrors.failedUpdateMonitorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMonitorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMonitorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMonitorDescription
    target = MonitorTarget()
