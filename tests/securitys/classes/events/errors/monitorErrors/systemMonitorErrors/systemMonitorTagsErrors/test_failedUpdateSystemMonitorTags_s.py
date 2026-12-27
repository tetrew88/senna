"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorTagsErrors.failedUpdateSystemMonitorTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemMonitorTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemMonitorTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemMonitorTags
    target = SystemMonitorTarget()
