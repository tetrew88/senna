"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStorageEvents.classLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_classLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassLoaded
    target = MainClassTarget()
    mothers = (ClassStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "classStorageEvent",
        "event": "class loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class loaded event",
        "classDescription": "class contained all basic information/functinality of a class loaded event"
    }
