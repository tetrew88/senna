"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorFilesChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorFilesChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorFilesChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorFilesChanged
    target = ExteriorTarget()
    mothers = (PlaceFilesChanged, ExteriorOperationEvent)
    defaultValues = {
        "placeAction": "changeFiles",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "exteriorOperationEvent",
        "event": "exterior files changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior files changed event",
        "classDescription": "class contained all basic information/functinality of an exterior files changed event"
    }