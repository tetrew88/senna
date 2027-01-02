"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personMetadataEvents.personDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonDescriptionUpdated
    target = PersonTarget()
    mothers = (PersonMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "personMetadataEvent",
        "event": "person description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person description updated event",
        "classDescription": "class contained all basic information/functinality of a person description updated event"
    }
