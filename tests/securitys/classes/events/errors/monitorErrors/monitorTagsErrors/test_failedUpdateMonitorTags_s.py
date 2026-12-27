"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorTagsErrors.failedUpdateMonitorTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMonitorTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMonitorTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMonitorTags
    target = MonitorTarget()
