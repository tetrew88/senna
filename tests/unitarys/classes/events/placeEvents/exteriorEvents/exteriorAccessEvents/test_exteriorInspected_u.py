"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorAccessEvents.exteriorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorInspected
    target = ExteriorTarget()
    mothers = (PlaceInspected, ExteriorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "exteriorAccessEvent",
        "event": "exterior inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior inspected event",
        "classDescription": "class contained all basic information/functinality of an exterior inspected event"
    }