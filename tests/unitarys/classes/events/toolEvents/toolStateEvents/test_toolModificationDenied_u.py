"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStateEvents.toolModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolModificationDenied
    target = ToolTarget()
    mothers = (ToolStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "toolStateEvent",
        "event": "tool modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of tool modification denied event",
        "classDescription": "class contained all basic information/functinality of a tool modification denied event"
    }
