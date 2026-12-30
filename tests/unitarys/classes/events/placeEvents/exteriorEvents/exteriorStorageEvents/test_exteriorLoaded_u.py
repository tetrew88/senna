"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStorageEvents.exteriorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorLoaded
    target = ExteriorTarget()
    mothers = (PlaceLoaded, ExteriorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "exteriorStorageEvent",
        "event": "exterior loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior loaded event",
        "classDescription": "class contained all basic information/functinality of an exterior loaded event"
    }