"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStorageEvents.classStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_classStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassStorageEvent
    target = MainClassTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "classStorageEvent",
        "event": "class storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class storage event",
        "classDescription": "class contained all basic information/functinality of a class storage event"
    }
