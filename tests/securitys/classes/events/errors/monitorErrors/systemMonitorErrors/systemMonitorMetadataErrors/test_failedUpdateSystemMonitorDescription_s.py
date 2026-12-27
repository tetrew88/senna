"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorMetadataErrors.failedUpdateSystemMonitorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemMonitorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemMonitorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemMonitorDescription
    target = SystemMonitorTarget()
