"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personMetadataEvents.personSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_personSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonSourceNameUpdated
    target = PersonTarget()
    mothers = (PersonMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "personMetadataEvent",
        "event": "person source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person source name updated event",
        "classDescription": "class contained all basic information/functinality of a person source name updated event"
    }
