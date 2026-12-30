"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorRenamed
    target = ExteriorTarget()
    mothers = (PlaceRenamed, ExteriorOperationEvent)
    defaultValues = {
        "placeAction": "rename",
        "placeAttributeName": "placeName",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "exteriorOperationEvent",
        "event": "exterior renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior renamed event",
        "classDescription": "class contained all basic information/functinality of an exterior renamed event"
    }