"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorTagsErrors.failedUpdateMonitorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMonitorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMonitorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMonitorTags
    target = MonitorTarget()
