"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorMetadataErrors.failedUpdateUserMonitorSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserMonitorSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserMonitorSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserMonitorSourceName
    target = UserMonitorTarget()
