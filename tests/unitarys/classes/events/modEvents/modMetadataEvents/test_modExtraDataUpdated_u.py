"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_modExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModExtraDataUpdated
    target = ModTarget()
    mothers = (ModMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "modMetadataEvent",
        "event": "mod extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod extra data updated event",
        "classDescription": "class contained all basic information/functinality of a mod extra data updated event"
    }
