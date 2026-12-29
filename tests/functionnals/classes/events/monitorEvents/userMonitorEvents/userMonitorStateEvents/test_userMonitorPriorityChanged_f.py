"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorPriorityChanged
    target = UserMonitorTarget()
