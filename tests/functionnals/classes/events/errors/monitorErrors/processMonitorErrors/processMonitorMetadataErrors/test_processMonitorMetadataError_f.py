"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorMetadataErrors.processMonitorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorMetadataError
    target = ProcessMonitorTarget()
