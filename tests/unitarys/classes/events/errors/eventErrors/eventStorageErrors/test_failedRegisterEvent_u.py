"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.failedRegisterEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterEvent
    target = EventTarget()
    mothers = (EventStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "eventStorageError",
        "event": "failed register event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register event error",
        "classDescription": "class contained all basic information/functinality of a failed register event error"
    }
