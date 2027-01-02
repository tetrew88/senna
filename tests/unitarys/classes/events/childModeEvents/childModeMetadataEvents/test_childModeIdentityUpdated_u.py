"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeIdentityUpdated
    target = ChildModeTarget()
    mothers = (ChildModeMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "childModeMetadataEvent",
        "event": "child mode identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode identity updated event",
        "classDescription": "class contained all basic information/functinality of a child mode identity updated event"
    }
