"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.keyboardToolEvents.keyboardToolEvent import *
from classes.tools.keyboardTools.keyboardTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_keyboardToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the KeyboardToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = KeyboardToolEvent
    target = ToolTarget(KeyboardTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "keyboardValue": "",
        "keyboardOperation": "",
        "eventType": "keyboardToolEvent",
        "event": "keyboard tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of keyboard tool event",
        "classDescription": "class contained all basic information/functinality of all keyboard tool event of the core"
    }
