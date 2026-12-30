"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorStateChanged
    target = ExteriorTarget()
    mothers = (PlaceStateChanged, ExteriorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "exteriorStateEvent",
        "event": "exterior state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior state changed event",
        "classDescription": "class contained all basic information/functinality of an exterior state changed event"
    }