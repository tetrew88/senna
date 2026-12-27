"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.failedSaveEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveEvent
    target = EventTarget()
    mothers = (EventStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "eventStorageError",
        "event": "failed save event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save event error",
        "classDescription": "class contained all basic information/functinality of a failed save event error"
    }
