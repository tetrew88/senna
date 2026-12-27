"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemSourceNameUpdated
    target = SystemTarget()
    mothers = (SystemMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "systemMetadataEvent",
        "event": "system source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system source name updated event",
        "classDescription": "class contained all basic information/functinality of a system source name updated event"
    }
