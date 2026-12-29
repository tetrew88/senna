"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorMetadataErrors.failedUpdateUserMonitorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserMonitorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserMonitorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserMonitorDescription
    target = UserMonitorTarget()
