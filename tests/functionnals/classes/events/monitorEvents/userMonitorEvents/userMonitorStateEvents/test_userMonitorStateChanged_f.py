"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorStateChanged
    target = UserMonitorTarget()
