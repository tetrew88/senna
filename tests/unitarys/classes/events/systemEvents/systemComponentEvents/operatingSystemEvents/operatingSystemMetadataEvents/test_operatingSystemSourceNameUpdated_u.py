"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemSourceNameUpdated
    target = OperatingSystemTarget()
    mothers = (SystemComponentSourceNameUpdated, OperatingSystemMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "operatingSystemMetadataEvent",
        "event": "operating system source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system source name updated event",
        "classDescription": "class contained all basic information/functinality of an operating system source name updated event"
    }
