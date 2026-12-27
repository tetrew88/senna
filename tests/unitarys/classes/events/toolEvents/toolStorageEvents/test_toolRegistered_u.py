"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolRegistered
    target = ToolTarget()
    mothers = (ToolStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "toolStorageEvent",
        "event": "tool registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool registered event",
        "classDescription": "class contained all basic information/functinality of a tool registered event"
    }
