"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessMetadataEvents.personAccessExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessExtraDataUpdated
    target = PersonAccessTarget()
    mothers = (PersonAccessMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "personAccessMetadataEvent",
        "event": "person access extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access extra data updated event",
        "classDescription": "class contained all basic information/functinality of a person access extra data updated event"
    }
