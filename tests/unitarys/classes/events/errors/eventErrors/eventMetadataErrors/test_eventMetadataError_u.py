"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.eventMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMetadataError
    target = EventTarget()
    mothers = (ClassMetadataError, EventError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "eventMetadataError",
        "event": "event metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of event metadata error",
        "classDescription": "class contained all basic information/functinality of all event metadata error of the core"
    }
