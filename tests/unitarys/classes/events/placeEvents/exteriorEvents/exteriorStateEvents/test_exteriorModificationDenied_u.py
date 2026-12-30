"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorModificationDenied
    target = ExteriorTarget()
    mothers = (PlaceModificationDenied, ExteriorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "exteriorStateEvent",
        "event": "exterior modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of exterior modification denied event",
        "classDescription": "class contained all basic information/functinality of an exterior modification denied event"
    }