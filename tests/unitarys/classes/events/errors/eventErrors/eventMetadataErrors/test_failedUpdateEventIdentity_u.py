"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.failedUpdateEventIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEventIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEventIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEventIdentity
    target = EventTarget()
    mothers = (EventMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "eventMetadataError",
        "event": "failed update event identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update event identity error",
        "classDescription": "class contained all basic information/functinality of a failed update event identity error"
    }
