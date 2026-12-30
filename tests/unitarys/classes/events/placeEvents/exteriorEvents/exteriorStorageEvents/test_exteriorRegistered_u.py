"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorRegistered
    target = ExteriorTarget()
    mothers = (PlaceRegistered, ExteriorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "exteriorStorageEvent",
        "event": "exterior registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior registered event",
        "classDescription": "class contained all basic information/functinality of an exterior registered event"
    }