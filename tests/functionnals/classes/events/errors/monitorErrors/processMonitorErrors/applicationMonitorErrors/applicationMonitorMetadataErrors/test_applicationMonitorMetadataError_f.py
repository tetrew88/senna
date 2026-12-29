"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorMetadataErrors.applicationMonitorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorMetadataError
    target = ApplicationMonitorTarget()
