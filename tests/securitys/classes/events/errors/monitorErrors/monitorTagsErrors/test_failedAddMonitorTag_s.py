"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorTagsErrors.failedAddMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddMonitorTag
    target = MonitorTarget()
