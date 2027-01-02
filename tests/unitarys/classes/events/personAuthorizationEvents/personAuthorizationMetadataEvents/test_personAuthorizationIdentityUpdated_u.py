"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationIdentityUpdated
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "personAuthorizationMetadataEvent",
        "event": "person authorization identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization identity updated event",
        "classDescription": "class contained all basic information/functinality of a person authorization identity updated event"
    }
