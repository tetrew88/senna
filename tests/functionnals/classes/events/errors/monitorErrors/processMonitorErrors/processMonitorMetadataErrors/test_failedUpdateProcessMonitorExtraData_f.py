"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorMetadataErrors.failedUpdateProcessMonitorExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessMonitorExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessMonitorExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessMonitorExtraData
    target = ProcessMonitorTarget()
