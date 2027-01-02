"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeCloned import *
from tests.commons.commonOperationTests_u import *

class Test_childModeCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ChildModeCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ChildModeCloned
    target = ChildModeTarget()
    mothers = (ChildModeLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "childModeLifeCycleEvent",
        "event": "child mode cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode cloned event",
        "classDescription": "class contained all basic information/functinality of a child mode cloned event"
    }
