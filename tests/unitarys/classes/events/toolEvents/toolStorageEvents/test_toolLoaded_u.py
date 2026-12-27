"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolLoaded
    target = ToolTarget()
    mothers = (ToolStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "toolStorageEvent",
        "event": "tool loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool loaded event",
        "classDescription": "class contained all basic information/functinality of a tool loaded event"
    }
