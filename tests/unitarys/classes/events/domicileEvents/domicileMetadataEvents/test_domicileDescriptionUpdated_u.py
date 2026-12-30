"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileMetadataEvents.domicileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileDescriptionUpdated
    target = DomicileTarget()
    mothers = (DomicileMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "domicileMetadataEvent",
        "event": "domicile description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile description updated event",
        "classDescription": "class contained all basic information/functinality of a domicile description updated event"
    }