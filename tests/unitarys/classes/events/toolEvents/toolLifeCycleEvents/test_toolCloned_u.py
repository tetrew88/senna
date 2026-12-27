"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolCloned import *
from tests.commons.commonOperationTests_u import *

class Test_toolCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ToolCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ToolCloned
    target = ToolTarget()
    mothers = (ToolLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "toolLifeCycleEvent",
        "event": "tool cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool cloned event",
        "classDescription": "class contained all basic information/functinality of a tool cloned event"
    }
