"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorMetadataErrors.systemMonitorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorMetadataError
    target = SystemMonitorTarget()
