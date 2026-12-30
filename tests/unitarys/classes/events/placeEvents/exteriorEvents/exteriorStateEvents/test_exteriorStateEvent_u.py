"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorStateEvent
    target = ExteriorTarget()
    mothers = (PlaceStateEvent, ExteriorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "exteriorStateEvent",
        "event": "exterior state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior state event",
        "classDescription": "class contained all basic information/functinality of an exterior state event"
    }