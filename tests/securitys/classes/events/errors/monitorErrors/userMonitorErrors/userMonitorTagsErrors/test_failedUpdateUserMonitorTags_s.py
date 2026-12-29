"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorTagsErrors.failedUpdateUserMonitorTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserMonitorTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserMonitorTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserMonitorTags
    target = UserMonitorTarget()
