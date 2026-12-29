"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorOperationEvents.userMonitorStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorStarted
    target = UserMonitorTarget()
