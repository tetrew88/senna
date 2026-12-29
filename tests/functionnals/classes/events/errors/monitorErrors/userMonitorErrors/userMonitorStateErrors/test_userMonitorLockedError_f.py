"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorLockedError
    target = UserMonitorTarget()
