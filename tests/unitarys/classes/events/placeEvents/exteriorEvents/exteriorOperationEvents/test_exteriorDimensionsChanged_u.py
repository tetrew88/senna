"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorDimensionsChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorDimensionsChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorDimensionsChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorDimensionsChanged
    target = ExteriorTarget()
    mothers = (PlaceDimensionsChanged, ExteriorOperationEvent)
    defaultValues = {
        "placeAction": "changeDimensions",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "exteriorOperationEvent",
        "event": "exterior dimensions changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior dimensions changed event",
        "classDescription": "class contained all basic information/functinality of an exterior dimensions changed event"
    }