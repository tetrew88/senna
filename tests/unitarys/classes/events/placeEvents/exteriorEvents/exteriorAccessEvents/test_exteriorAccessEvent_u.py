"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorAccessEvents.exteriorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorAccessEvent
    target = ExteriorTarget()
    mothers = (PlaceAccessEvent, ExteriorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "exteriorAccessEvent",
        "event": "exterior access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior access event",
        "classDescription": "class contained all basic information/functinality of an exterior access event"
    }