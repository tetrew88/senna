"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorMetadataErrors.failedUpdateUserMonitorIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserMonitorIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserMonitorIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserMonitorIdentity
    target = UserMonitorTarget()
