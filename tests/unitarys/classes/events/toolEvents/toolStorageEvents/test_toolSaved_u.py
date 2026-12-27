"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolSaved
    target = ToolTarget()
    mothers = (ToolStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "toolStorageEvent",
        "event": "tool saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool saved event",
        "classDescription": "class contained all basic information/functinality of a tool saved event"
    }
