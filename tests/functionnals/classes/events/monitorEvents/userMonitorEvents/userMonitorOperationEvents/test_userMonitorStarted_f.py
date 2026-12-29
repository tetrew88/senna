"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorOperationEvents.userMonitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorStarted
    target = UserMonitorTarget()
