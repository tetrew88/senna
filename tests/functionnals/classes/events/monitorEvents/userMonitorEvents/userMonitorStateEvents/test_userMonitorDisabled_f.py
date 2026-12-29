"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorDisabled
    target = UserMonitorTarget()
