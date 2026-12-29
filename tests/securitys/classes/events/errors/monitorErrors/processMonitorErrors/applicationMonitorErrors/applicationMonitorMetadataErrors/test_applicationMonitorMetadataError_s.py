"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorMetadataErrors.applicationMonitorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorMetadataError
    target = ApplicationMonitorTarget()
