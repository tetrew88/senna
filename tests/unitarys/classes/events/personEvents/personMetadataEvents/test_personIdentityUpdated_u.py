"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personMetadataEvents.personIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonIdentityUpdated
    target = PersonTarget()
    mothers = (PersonMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "personMetadataEvent",
        "event": "person identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person identity updated event",
        "classDescription": "class contained all basic information/functinality of a person identity updated event"
    }
