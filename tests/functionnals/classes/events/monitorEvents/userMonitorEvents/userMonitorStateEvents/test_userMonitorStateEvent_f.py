"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.userMonitorEvents.userMonitorStateEvents.userMonitorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorStateEvent
    target = UserMonitorTarget()
