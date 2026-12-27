"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolUnregistered
    target = ToolTarget()
    mothers = (ToolStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "toolStorageEvent",
        "event": "tool unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool unregistered event",
        "classDescription": "class contained all basic information/functinality of a tool unregistered event"
    }
