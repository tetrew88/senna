"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorMetadataErrors.failedUpdateApplicationMonitorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateApplicationMonitorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateApplicationMonitorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateApplicationMonitorDescription
    target = ApplicationMonitorTarget()
