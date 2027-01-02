"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessMetadataEvents.personAccessDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessDescriptionUpdated
    target = PersonAccessTarget()
    mothers = (PersonAccessMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "personAccessMetadataEvent",
        "event": "person access description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access description updated event",
        "classDescription": "class contained all basic information/functinality of a person access description updated event"
    }
