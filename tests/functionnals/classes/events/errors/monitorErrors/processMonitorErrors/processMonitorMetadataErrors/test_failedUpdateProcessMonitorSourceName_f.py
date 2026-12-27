"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorMetadataErrors.failedUpdateProcessMonitorSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessMonitorSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessMonitorSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessMonitorSourceName
    target = ProcessMonitorTarget()
