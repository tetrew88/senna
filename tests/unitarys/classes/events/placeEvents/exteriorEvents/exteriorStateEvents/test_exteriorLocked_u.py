"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorLocked
    target = ExteriorTarget()
    mothers = (PlaceLocked, ExteriorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "exteriorStateEvent",
        "event": "exterior locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior locked event",
        "classDescription": "class contained all basic information/functinality of an exterior locked event"
    }