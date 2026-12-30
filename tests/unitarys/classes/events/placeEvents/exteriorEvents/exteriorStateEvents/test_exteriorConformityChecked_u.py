"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorStateEvents.exteriorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorConformityChecked
    target = ExteriorTarget()
    mothers = (PlaceConformityChecked, ExteriorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "exteriorStateEvent",
        "event": "exterior conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior conformity checked event",
        "classDescription": "class contained all basic information/functinality of an exterior conformity checked event"
    }