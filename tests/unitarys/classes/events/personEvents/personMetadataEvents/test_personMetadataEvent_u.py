"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personMetadataEvents.personMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonMetadataEvent
    target = PersonTarget()
    mothers = (ClassMetadataEvent, PersonEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "personMetadataEvent",
        "event": "person metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person metadata event",
        "classDescription": "class contained all basic information/functinality of a person metadata event"
    }
