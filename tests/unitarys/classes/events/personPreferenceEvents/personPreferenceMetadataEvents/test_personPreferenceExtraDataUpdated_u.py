"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceExtraDataUpdated
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "personPreferenceMetadataEvent",
        "event": "person preference extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference extra data updated event",
        "classDescription": "class contained all basic information/functinality of a person preference extra data updated event"
    }
