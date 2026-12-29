"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.userMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorLifeCycleError
    target = UserMonitorTarget()
