"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationMetadataEvent
    target = PersonAuthorizationTarget()
    mothers = (ClassMetadataEvent, PersonAuthorizationEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "personAuthorizationMetadataEvent",
        "event": "person authorization metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization metadata event",
        "classDescription": "class contained all basic information/functinality of a person authorization metadata event"
    }
