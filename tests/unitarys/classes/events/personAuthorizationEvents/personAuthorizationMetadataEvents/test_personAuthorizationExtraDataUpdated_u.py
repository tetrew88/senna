"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationExtraDataUpdated
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "personAuthorizationMetadataEvent",
        "event": "person authorization extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization extra data updated event",
        "classDescription": "class contained all basic information/functinality of a person authorization extra data updated event"
    }
