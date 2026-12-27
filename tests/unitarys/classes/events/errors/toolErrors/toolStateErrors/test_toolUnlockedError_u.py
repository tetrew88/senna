"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolUnlockedError
    target = ToolTarget()
    mothers = (ToolStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "toolStateError",
        "event": "tool unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of tool unlocked error",
        "classDescription": "class contained all basic information/functinality of a tool unlocked error"
    }
