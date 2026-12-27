"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentIdentityUpdated
    target = SystemComponentTarget()
    mothers = (SystemComponentMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "systemComponentMetadataEvent",
        "event": "system component identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component identity updated event",
        "classDescription": "class contained all basic information/functinality of a system component identity updated event"
    }
