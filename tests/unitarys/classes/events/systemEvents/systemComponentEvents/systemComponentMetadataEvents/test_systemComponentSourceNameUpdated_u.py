"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentSourceNameUpdated
    target = SystemComponentTarget()
    mothers = (SystemComponentMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "systemComponentMetadataEvent",
        "event": "system component source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component source name updated event",
        "classDescription": "class contained all basic information/functinality of a system component source name updated event"
    }
