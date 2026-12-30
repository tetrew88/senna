"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorUnregistered
    target = ExteriorTarget()
    mothers = (PlaceUnregistered, ExteriorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "exteriorStorageEvent",
        "event": "exterior unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior unregistered event",
        "classDescription": "class contained all basic information/functinality of an exterior unregistered event"
    }