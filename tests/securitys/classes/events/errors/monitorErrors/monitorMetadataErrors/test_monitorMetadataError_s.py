"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorMetadataErrors.monitorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorMetadataError
    target = MonitorTarget()
