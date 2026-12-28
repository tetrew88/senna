"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modCloned import *
from tests.commons.commonOperationTests_u import *

class Test_modCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ModCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ModCloned
    target = ModTarget()
    mothers = (ModLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "modLifeCycleEvent",
        "event": "mod cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod cloned event",
        "classDescription": "class contained all basic information/functinality of a mod cloned event"
    }
