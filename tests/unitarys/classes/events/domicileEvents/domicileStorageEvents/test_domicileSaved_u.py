"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStorageEvents.domicileSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileSaved
    target = DomicileTarget()
    mothers = (DomicileStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "domicileStorageEvent",
        "event": "domicile saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile saved event",
        "classDescription": "class contained all basic information/functinality of a domicile saved event"
    }