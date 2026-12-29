"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.qtToolEvents.qtToolEvent import *
from classes.tools.qtTools.qtTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_qtToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the QtToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = QtToolEvent
    target = ToolTarget(QtTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "graphicElementName": "",
        "graphicAction": "",
        "eventType": "qtToolEvent",
        "event": "qt tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of qt tool event",
        "classDescription": "class contained all basic information/functinality of all qt tool event of the core"
    }
