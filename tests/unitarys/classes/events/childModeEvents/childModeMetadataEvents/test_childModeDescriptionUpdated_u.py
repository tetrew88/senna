"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeDescriptionUpdated
    target = ChildModeTarget()
    mothers = (ChildModeMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "childModeMetadataEvent",
        "event": "child mode description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode description updated event",
        "classDescription": "class contained all basic information/functinality of a child mode description updated event"
    }
