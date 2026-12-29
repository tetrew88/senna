"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedCheckUserMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckUserMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckUserMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckUserMonitorConformity
    target = UserMonitorTarget()
