"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeSourceNameUpdated
    target = ChildModeTarget()
    mothers = (ChildModeMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "childModeMetadataEvent",
        "event": "child mode source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode source name updated event",
        "classDescription": "class contained all basic information/functinality of a child mode source name updated event"
    }
