"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileMetadataEvents.domicileMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMetadataEvent
    target = DomicileTarget()
    mothers = (ClassMetadataEvent, DomicileEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "domicileMetadataEvent",
        "event": "domicile metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile metadata event",
        "classDescription": "class contained all basic information/functinality of a domicile metadata event"
    }