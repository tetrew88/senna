"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.failedUpdateEventSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEventSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEventSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEventSourceName
    target = EventTarget()
    mothers = (EventMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "eventMetadataError",
        "event": "failed update event source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update event source name error",
        "classDescription": "class contained all basic information/functinality of a failed update event source name error"
    }
