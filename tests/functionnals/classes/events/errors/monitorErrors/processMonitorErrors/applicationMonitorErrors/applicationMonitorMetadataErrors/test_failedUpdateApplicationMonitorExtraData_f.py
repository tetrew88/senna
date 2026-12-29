"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorMetadataErrors.failedUpdateApplicationMonitorExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateApplicationMonitorExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateApplicationMonitorExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateApplicationMonitorExtraData
    target = ApplicationMonitorTarget()
