"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorTagsErrors.failedAddUserMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddUserMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddUserMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddUserMonitorTag
    target = UserMonitorTarget()
