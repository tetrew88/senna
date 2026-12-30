"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorUnlocked
    target = ExteriorTarget()
    mothers = (PlaceUnlocked, ExteriorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "exteriorStateEvent",
        "event": "exterior unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior unlocked event",
        "classDescription": "class contained all basic information/functinality of an exterior unlocked event"
    }