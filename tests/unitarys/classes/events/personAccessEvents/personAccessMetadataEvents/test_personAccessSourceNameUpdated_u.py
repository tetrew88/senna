"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessMetadataEvents.personAccessSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessSourceNameUpdated
    target = PersonAccessTarget()
    mothers = (PersonAccessMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "personAccessMetadataEvent",
        "event": "person access source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access source name updated event",
        "classDescription": "class contained all basic information/functinality of a person access source name updated event"
    }
