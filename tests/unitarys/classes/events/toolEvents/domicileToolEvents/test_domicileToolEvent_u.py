"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.domicileToolEvents.domicileToolEvent import *
from classes.tools.homeAutomationTools.domicileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileToolEvent
    target = ToolTarget(DomicileTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "domicileAction": "",
        "eventType": "domicileToolEvent",
        "event": "domicile tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile tool event",
        "classDescription": "class contained all basic information/functinality of all domicile tool event of the core"
    }