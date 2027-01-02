"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessMetadataEvents.personAccessMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessMetadataEvent
    target = PersonAccessTarget()
    mothers = (ClassMetadataEvent, PersonAccessEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "personAccessMetadataEvent",
        "event": "person access metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access metadata event",
        "classDescription": "class contained all basic information/functinality of a person access metadata event"
    }
