"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorTagsErrors.failedRemoveUserMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveUserMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveUserMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveUserMonitorTag
    target = UserMonitorTarget()
