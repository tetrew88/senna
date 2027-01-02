"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessMetadataEvents.personAccessIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessIdentityUpdated
    target = PersonAccessTarget()
    mothers = (PersonAccessMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "personAccessMetadataEvent",
        "event": "person access identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access identity updated event",
        "classDescription": "class contained all basic information/functinality of a person access identity updated event"
    }
