"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personMetadataEvents.personExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonExtraDataUpdated
    target = PersonTarget()
    mothers = (PersonMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "personMetadataEvent",
        "event": "person extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person extra data updated event",
        "classDescription": "class contained all basic information/functinality of a person extra data updated event"
    }
