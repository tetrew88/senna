"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorMetadataErrors.failedUpdateUserMonitorSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserMonitorSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserMonitorSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserMonitorSourceName
    target = UserMonitorTarget()
