"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStorageEvents.classRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_classRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassRegistered
    target = MainClassTarget()
    mothers = (ClassStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "classStorageEvent",
        "event": "class registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class registered event",
        "classDescription": "class contained all basic information/functinality of a class registered event"
    }
