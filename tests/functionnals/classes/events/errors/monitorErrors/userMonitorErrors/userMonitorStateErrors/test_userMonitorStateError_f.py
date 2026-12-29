"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorStateError
    target = UserMonitorTarget()
