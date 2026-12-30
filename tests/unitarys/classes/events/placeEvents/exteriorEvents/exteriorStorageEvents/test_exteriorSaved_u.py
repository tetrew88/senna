"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorSaved
    target = ExteriorTarget()
    mothers = (PlaceSaved, ExteriorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "exteriorStorageEvent",
        "event": "exterior saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior saved event",
        "classDescription": "class contained all basic information/functinality of an exterior saved event"
    }