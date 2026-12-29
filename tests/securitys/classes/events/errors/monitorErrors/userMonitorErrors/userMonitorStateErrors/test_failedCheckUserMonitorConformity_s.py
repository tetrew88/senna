"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedCheckUserMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckUserMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckUserMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckUserMonitorConformity
    target = UserMonitorTarget()
