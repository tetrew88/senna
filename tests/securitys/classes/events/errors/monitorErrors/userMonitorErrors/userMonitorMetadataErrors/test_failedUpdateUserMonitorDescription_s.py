"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorMetadataErrors.failedUpdateUserMonitorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserMonitorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserMonitorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserMonitorDescription
    target = UserMonitorTarget()
