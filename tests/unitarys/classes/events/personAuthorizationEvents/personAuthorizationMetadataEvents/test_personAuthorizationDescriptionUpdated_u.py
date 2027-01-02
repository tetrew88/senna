"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationDescriptionUpdated
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "personAuthorizationMetadataEvent",
        "event": "person authorization description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization description updated event",
        "classDescription": "class contained all basic information/functinality of a person authorization description updated event"
    }
