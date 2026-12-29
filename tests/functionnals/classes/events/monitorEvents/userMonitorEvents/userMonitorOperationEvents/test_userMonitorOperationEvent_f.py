"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorOperationEvents.userMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorOperationEvent
    target = UserMonitorTarget()
