"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorStateEvent
    target = UserMonitorTarget()
