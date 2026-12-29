"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorLifeCycleEvents.userMonitorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorExpired
    target = UserMonitorTarget()
