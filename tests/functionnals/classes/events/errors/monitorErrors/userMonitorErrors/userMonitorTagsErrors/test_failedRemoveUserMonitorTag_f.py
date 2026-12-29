"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorTagsErrors.failedRemoveUserMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveUserMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveUserMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveUserMonitorTag
    target = UserMonitorTarget()
