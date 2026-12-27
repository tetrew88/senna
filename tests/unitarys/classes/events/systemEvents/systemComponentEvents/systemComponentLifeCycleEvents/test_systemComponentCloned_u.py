"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentCloned import *
from tests.commons.commonOperationTests_u import *

class Test_systemComponentCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = SystemComponentCloned
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "systemComponentLifeCycleEvent",
        "event": "system component cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component cloned event",
        "classDescription": "class contained all basic information/functinality of a system component cloned event"
    }
