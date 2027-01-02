"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceIdentityUpdated
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "personPreferenceMetadataEvent",
        "event": "person preference identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference identity updated event",
        "classDescription": "class contained all basic information/functinality of a person preference identity updated event"
    }
