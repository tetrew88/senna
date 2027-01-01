"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.notificationToolEvents.notificationToolEvent import *
from classes.tools.notificationTools.notificationTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationToolEvent
    target = ToolTarget(NotificationTool)
