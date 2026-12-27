"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStorageEvents.classSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_classSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassSaved
    target = MainClassTarget()
    mothers = (ClassStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "classStorageEvent",
        "event": "class saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class saved event",
        "classDescription": "class contained all basic information/functinality of a class saved event"
    }
