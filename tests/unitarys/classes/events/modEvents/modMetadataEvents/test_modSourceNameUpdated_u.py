"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModSourceNameUpdated
    target = ModTarget()
    mothers = (ModMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "modMetadataEvent",
        "event": "mod source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod source name updated event",
        "classDescription": "class contained all basic information/functinality of a mod source name updated event"
    }
