"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeExtraDataUpdated
    target = ChildModeTarget()
    mothers = (ChildModeMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "childModeMetadataEvent",
        "event": "child mode extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode extra data updated event",
        "classDescription": "class contained all basic information/functinality of a child mode extra data updated event"
    }
