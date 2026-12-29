"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorTagsErrors.failedAddApplicationMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddApplicationMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddApplicationMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddApplicationMonitorTag
    target = ApplicationMonitorTarget()
