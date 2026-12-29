"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorTagsErrors.failedUpdateUserMonitorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserMonitorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserMonitorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserMonitorTags
    target = UserMonitorTarget()
