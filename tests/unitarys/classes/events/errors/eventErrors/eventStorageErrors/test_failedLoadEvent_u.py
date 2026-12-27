"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.failedLoadEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadEvent
    target = EventTarget()
    mothers = (EventStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "eventStorageError",
        "event": "failed load event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load event error",
        "classDescription": "class contained all basic information/functinality of a failed load event error"
    }
