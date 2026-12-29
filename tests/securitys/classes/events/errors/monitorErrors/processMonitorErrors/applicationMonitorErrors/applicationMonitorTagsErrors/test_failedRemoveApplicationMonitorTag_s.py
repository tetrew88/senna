"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorTagsErrors.failedRemoveApplicationMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveApplicationMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveApplicationMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveApplicationMonitorTag
    target = ApplicationMonitorTarget()
