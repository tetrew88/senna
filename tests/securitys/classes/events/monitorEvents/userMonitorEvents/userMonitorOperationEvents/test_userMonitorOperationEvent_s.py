"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorOperationEvents.userMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorOperationEvent
    target = UserMonitorTarget()
