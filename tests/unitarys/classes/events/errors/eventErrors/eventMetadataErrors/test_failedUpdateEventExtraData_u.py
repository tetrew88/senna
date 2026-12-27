"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventMetadataErrors.failedUpdateEventExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEventExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEventExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEventExtraData
    target = EventTarget()
    mothers = (EventMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "eventMetadataError",
        "event": "failed update event extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update event extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update event extra data error"
    }
