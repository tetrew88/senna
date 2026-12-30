"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorTagsEvents.exteriorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorTagsEvent
    target = ExteriorTarget()
    mothers = (PlaceTagsEvent, ExteriorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "exteriorTagsEvent",
        "event": "exterior tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior tags event",
        "classDescription": "class contained all basic information/functinality of an exterior tags event"
    }