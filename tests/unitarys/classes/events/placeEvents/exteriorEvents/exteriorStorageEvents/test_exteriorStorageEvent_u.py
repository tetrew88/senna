"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorStorageEvent
    target = ExteriorTarget()
    mothers = (PlaceStorageEvent, ExteriorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "exteriorStorageEvent",
        "event": "exterior storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior storage event",
        "classDescription": "class contained all basic information/functinality of an exterior storage event"
    }