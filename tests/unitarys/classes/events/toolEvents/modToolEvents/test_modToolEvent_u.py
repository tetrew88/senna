"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.modToolEvents.modToolEvent import *
from classes.tools.modTools.modTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_modToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModToolEvent
    target = ToolTarget(ModTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "modName": "",
        "modAction": "",
        "eventType": "modToolEvent",
        "event": "mod tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod tool event",
        "classDescription": "class contained all basic information/functinality of all mod tool event of the core"
    }
