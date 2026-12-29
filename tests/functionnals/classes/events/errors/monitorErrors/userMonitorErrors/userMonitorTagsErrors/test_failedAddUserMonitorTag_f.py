"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorTagsErrors.failedAddUserMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddUserMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddUserMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddUserMonitorTag
    target = UserMonitorTarget()
