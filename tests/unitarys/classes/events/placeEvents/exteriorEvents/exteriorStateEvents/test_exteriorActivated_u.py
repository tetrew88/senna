"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorActivated
    target = ExteriorTarget()
    mothers = (PlaceActivated, ExteriorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "exteriorStateEvent",
        "event": "exterior activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior activated event",
        "classDescription": "class contained all basic information/functinality of an exterior activated event"
    }