"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorMetadataErrors.failedUpdateApplicationMonitorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateApplicationMonitorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateApplicationMonitorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateApplicationMonitorDescription
    target = ApplicationMonitorTarget()
