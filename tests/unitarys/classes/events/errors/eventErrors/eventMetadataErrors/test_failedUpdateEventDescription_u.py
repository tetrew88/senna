"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.failedUpdateEventDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEventDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEventDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEventDescription
    target = EventTarget()
    mothers = (EventMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "eventMetadataError",
        "event": "failed update event description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update event description error",
        "classDescription": "class contained all basic information/functinality of a failed update event description error"
    }
