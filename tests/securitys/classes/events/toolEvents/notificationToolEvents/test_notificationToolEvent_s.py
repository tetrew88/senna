"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.notificationToolEvents.notificationToolEvent import *
from classes.tools.notificationTools.notificationTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationToolEvent
    target = ToolTarget(NotificationTool)
