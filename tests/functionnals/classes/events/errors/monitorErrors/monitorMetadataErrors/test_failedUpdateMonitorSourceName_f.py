"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorMetadataErrors.failedUpdateMonitorSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMonitorSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMonitorSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMonitorSourceName
    target = MonitorTarget()
