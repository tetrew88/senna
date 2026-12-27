"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorTagsErrors.failedAddMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddMonitorTag
    target = MonitorTarget()
