"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorMetadataErrors.failedUpdateProcessMonitorSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessMonitorSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessMonitorSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessMonitorSourceName
    target = ProcessMonitorTarget()
