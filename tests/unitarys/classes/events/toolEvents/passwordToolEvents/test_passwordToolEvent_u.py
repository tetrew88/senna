"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.passwordToolEvents.passwordToolEvent import *
from classes.tools.passwordTools.passwordTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_passwordToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PasswordToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PasswordToolEvent
    target = ToolTarget(PasswordTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "passwordAction": "",
        "eventType": "passwordToolEvent",
        "event": "password tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of password tool event",
        "classDescription": "class contained all basic information/functinality of all password tool event of the core"
    }
