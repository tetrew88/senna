"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorPriorityChanged
    target = ExteriorTarget()
    mothers = (PlacePriorityChanged, ExteriorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "exteriorStateEvent",
        "event": "exterior priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior priority changed event",
        "classDescription": "class contained all basic information/functinality of an exterior priority changed event"
    }