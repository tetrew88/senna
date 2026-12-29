"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.userToolEvents.userToolEvent import *
from classes.tools.userTools.userTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_userToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserToolEvent
    target = ToolTarget(UserTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "userAction": "",
        "eventType": "userToolEvent",
        "event": "user tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user tool event",
        "classDescription": "class contained all basic information/functinality of all user tool event of the core"
    }
