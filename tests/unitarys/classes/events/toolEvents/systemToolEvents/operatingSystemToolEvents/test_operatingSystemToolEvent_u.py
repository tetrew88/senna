"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.operatingSystemToolEvents.operatingSystemToolEvent import *
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemToolEvent
    target = ToolTarget(OperatingSystemTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "operatingSystemValue": "",
        "operatingSystemAction": "",
        "eventType": "operatingSystemToolEvent",
        "event": "operating system tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system tool event",
        "classDescription": "class contained all basic information/functinality of all operating system tool event of the core"
    }
