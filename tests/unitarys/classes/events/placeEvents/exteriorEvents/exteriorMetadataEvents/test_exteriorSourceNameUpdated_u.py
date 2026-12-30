"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorSourceNameUpdated
    target = ExteriorTarget()
    mothers = (PlaceSourceNameUpdated, ExteriorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "exteriorMetadataEvent",
        "event": "exterior source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior source name updated event",
        "classDescription": "class contained all basic information/functinality of an exterior source name updated event"
    }