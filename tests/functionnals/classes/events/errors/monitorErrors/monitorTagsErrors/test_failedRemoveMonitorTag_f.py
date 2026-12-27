"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorTagsErrors.failedRemoveMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveMonitorTag
    target = MonitorTarget()
