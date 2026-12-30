"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorIdentityUpdated
    target = ExteriorTarget()
    mothers = (PlaceIdentityUpdated, ExteriorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "exteriorMetadataEvent",
        "event": "exterior identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior identity updated event",
        "classDescription": "class contained all basic information/functinality of an exterior identity updated event"
    }