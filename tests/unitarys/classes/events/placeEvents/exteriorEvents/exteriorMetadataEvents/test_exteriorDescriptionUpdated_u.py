"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorMetadataEvents.exteriorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorDescriptionUpdated
    target = ExteriorTarget()
    mothers = (PlaceDescriptionUpdated, ExteriorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "exteriorMetadataEvent",
        "event": "exterior description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior description updated event",
        "classDescription": "class contained all basic information/functinality of an exterior description updated event"
    }