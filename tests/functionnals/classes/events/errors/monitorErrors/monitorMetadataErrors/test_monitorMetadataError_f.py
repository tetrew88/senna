"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorMetadataErrors.monitorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorMetadataError
    target = MonitorTarget()
