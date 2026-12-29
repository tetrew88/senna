"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorTagsErrors.failedUpdateModMonitorTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateModMonitorTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateModMonitorTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateModMonitorTags
    target = ModMonitorTarget()
