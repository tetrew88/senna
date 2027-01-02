"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceDescriptionUpdated
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "personPreferenceMetadataEvent",
        "event": "person preference description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference description updated event",
        "classDescription": "class contained all basic information/functinality of a person preference description updated event"
    }
