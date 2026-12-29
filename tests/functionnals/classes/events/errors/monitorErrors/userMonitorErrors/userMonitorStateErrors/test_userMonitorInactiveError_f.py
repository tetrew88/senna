"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorInactiveError
    target = UserMonitorTarget()
