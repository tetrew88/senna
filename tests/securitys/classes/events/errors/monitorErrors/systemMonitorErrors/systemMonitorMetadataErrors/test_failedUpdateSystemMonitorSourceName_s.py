"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorMetadataErrors.failedUpdateSystemMonitorSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemMonitorSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemMonitorSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemMonitorSourceName
    target = SystemMonitorTarget()
