"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorMetadataErrors.failedUpdateProcessMonitorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessMonitorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessMonitorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessMonitorDescription
    target = ProcessMonitorTarget()
