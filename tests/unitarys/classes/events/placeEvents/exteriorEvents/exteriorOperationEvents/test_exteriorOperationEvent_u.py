"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorOperationEvent
    target = ExteriorTarget()
    mothers = (PlaceOperationEvent, ExteriorEvent)
    defaultValues = {
        "placeAction": "",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "exteriorOperationEvent",
        "event": "exterior operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior operation event",
        "classDescription": "class contained all basic information/functinality of all exterior operation event of the core"
    }