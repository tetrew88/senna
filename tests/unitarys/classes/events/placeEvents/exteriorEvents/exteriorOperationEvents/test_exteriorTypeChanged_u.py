"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorTypeChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorTypeChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorTypeChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorTypeChanged
    target = ExteriorTarget()
    mothers = (PlaceTypeChanged, ExteriorOperationEvent)
    defaultValues = {
        "placeAction": "changeType",
        "placeAttributeName": "placeType",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "exteriorOperationEvent",
        "event": "exterior type changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior type changed event",
        "classDescription": "class contained all basic information/functinality of an exterior type changed event"
    }