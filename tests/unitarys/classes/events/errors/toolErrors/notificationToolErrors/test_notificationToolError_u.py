"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.notificationToolErrors.notificationToolError import *
from classes.tools.notificationTools.notificationTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_notificationToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NotificationToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NotificationToolError
    target = ToolTarget(NotificationTool)
    mothers = (NotificationToolEvent, ToolError)
    defaultValues = {
        "notificationValue": "",
        "notificationOperation": "",
        "eventType": "notificationToolError",
        "event": "notification tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of notification tool error",
        "classDescription": "class contained all basic information/functinality of all notification tool error of the core"
    }
