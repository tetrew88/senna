"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModIdentityUpdated
    target = ModTarget()
    mothers = (ModMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "modMetadataEvent",
        "event": "mod identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod identity updated event",
        "classDescription": "class contained all basic information/functinality of a mod identity updated event"
    }
