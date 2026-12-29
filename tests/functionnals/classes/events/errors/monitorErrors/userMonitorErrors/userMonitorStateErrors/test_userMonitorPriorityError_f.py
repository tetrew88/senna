"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorPriorityError
    target = UserMonitorTarget()
