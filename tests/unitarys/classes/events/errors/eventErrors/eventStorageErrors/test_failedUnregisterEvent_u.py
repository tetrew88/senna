"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.failedUnregisterEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterEvent
    target = EventTarget()
    mothers = (EventStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "eventStorageError",
        "event": "failed unregister event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister event error",
        "classDescription": "class contained all basic information/functinality of a failed unregister event error"
    }
