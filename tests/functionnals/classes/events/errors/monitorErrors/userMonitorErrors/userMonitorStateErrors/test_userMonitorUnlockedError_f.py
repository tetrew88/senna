"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorUnlockedError
    target = UserMonitorTarget()
