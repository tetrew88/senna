"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStorageEvents.domicileStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileStorageEvent
    target = DomicileTarget()
    mothers = (ClassStorageEvent, DomicileEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "domicileStorageEvent",
        "event": "domicile storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile storage event",
        "classDescription": "class contained all basic information/functinality of a domicile storage event"
    }