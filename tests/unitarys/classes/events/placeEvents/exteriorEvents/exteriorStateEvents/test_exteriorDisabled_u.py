"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorDisabled
    target = ExteriorTarget()
    mothers = (PlaceDisabled, ExteriorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "exteriorStateEvent",
        "event": "exterior disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior disabled event",
        "classDescription": "class contained all basic information/functinality of an exterior disabled event"
    }