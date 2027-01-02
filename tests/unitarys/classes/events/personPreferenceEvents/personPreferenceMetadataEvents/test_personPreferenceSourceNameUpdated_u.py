"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceSourceNameUpdated
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "personPreferenceMetadataEvent",
        "event": "person preference source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference source name updated event",
        "classDescription": "class contained all basic information/functinality of a person preference source name updated event"
    }
