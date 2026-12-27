"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorMetadataErrors.processMonitorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorMetadataError
    target = ProcessMonitorTarget()
