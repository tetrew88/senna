"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorMetadataErrors.failedUpdateModMonitorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateModMonitorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateModMonitorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateModMonitorDescription
    target = ModMonitorTarget()
