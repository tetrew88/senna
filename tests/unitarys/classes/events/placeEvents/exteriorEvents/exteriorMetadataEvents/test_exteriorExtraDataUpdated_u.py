"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorExtraDataUpdated
    target = ExteriorTarget()
    mothers = (PlaceExtraDataUpdated, ExteriorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "exteriorMetadataEvent",
        "event": "exterior extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior extra data updated event",
        "classDescription": "class contained all basic information/functinality of an exterior extra data updated event"
    }