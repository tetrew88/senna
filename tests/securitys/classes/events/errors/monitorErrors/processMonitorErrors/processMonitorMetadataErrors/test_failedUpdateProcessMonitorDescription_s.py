"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorMetadataErrors.failedUpdateProcessMonitorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessMonitorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessMonitorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessMonitorDescription
    target = ProcessMonitorTarget()
