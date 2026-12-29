"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorTagsErrors.failedRemoveApplicationMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveApplicationMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveApplicationMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveApplicationMonitorTag
    target = ApplicationMonitorTarget()
