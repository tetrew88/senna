"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceMetadataEvent
    target = PersonPreferenceTarget()
    mothers = (ClassMetadataEvent, PersonPreferenceEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "personPreferenceMetadataEvent",
        "event": "person preference metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference metadata event",
        "classDescription": "class contained all basic information/functinality of a person preference metadata event"
    }
