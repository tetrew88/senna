"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.notificationToolEvents.notificationToolEvent import *
from classes.tools.notificationTools.notificationTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationToolEvent
    target = ToolTarget(NotificationTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "notificationValue": "",
        "notificationOperation": "",
        "eventType": "notificationToolEvent",
        "event": "notification tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification tool event",
        "classDescription": "class contained all basic information/functinality of all notification tool event of the core"
    }
