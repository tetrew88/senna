"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModDescriptionUpdated
    target = ModTarget()
    mothers = (ModMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "modMetadataEvent",
        "event": "mod description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod description updated event",
        "classDescription": "class contained all basic information/functinality of a mod description updated event"
    }
