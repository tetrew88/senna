"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationSourceNameUpdated
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "personAuthorizationMetadataEvent",
        "event": "person authorization source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization source name updated event",
        "classDescription": "class contained all basic information/functinality of a person authorization source name updated event"
    }
