"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.systemStockageToolEvents.systemStockageToolEvent import *
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageToolEvent
    target = ToolTarget(SystemStockageTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "stockagePath": "",
        "stockageAction": "",
        "eventType": "systemStockageToolEvent",
        "event": "system stockage tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage tool event",
        "classDescription": "class contained all basic information/functinality of all system stockage tool event of the core"
    }
