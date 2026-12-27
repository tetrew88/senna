"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStorageErrors.eventStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventStorageError
    target = EventTarget()
    mothers = (ClassStorageError, EventError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "eventStorageError",
        "event": "event storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of event storage error",
        "classDescription": "class contained all basic information/functinality of all event storage error of the core"
    }
