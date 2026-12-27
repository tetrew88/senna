"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStorageEvents.classUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_classUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassUnregistered
    target = MainClassTarget()
    mothers = (ClassStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "classStorageEvent",
        "event": "class unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class unregistered event",
        "classDescription": "class contained all basic information/functinality of a class unregistered event"
    }
