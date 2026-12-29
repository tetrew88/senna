"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorTagsErrors.failedAddApplicationMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddApplicationMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddApplicationMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddApplicationMonitorTag
    target = ApplicationMonitorTarget()
