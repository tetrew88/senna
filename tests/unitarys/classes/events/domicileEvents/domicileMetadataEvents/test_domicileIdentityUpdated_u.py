"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileMetadataEvents.domicileIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileIdentityUpdated
    target = DomicileTarget()
    mothers = (DomicileMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "domicileMetadataEvent",
        "event": "domicile identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile identity updated event",
        "classDescription": "class contained all basic information/functinality of a domicile identity updated event"
    }