"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolStorageEvent
    target = ToolTarget()
    mothers = (ClassStorageEvent, ToolEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "toolStorageEvent",
        "event": "tool storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool storage event",
        "classDescription": "class contained all basic information/functinality of a tool storage event"
    }
