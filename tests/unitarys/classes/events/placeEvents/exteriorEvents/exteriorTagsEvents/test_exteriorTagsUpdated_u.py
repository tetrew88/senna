"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorTagsEvents.exteriorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorTagsUpdated
    target = ExteriorTarget()
    mothers = (PlaceTagsUpdated, ExteriorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "exteriorTagsEvent",
        "event": "exterior tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior tags updated event",
        "classDescription": "class contained all basic information/functinality of an exterior tags updated event"
    }