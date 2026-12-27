"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemIdentityUpdated
    target = SystemTarget()
    mothers = (SystemMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "systemMetadataEvent",
        "event": "system identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system identity updated event",
        "classDescription": "class contained all basic information/functinality of a system identity updated event"
    }
