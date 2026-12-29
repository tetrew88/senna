"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorOperationEvents.userMonitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorStopped
    target = UserMonitorTarget()
