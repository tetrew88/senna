"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemIdentityUpdated
    target = OperatingSystemTarget()
    mothers = (SystemComponentIdentityUpdated, OperatingSystemMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "operatingSystemMetadataEvent",
        "event": "operating system identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system identity updated event",
        "classDescription": "class contained all basic information/functinality of an operating system identity updated event"
    }
