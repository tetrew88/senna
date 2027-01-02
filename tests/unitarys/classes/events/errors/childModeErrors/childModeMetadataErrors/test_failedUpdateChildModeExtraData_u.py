"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.failedUpdateChildModeExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateChildModeExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateChildModeExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateChildModeExtraData
    target = ChildModeTarget()
    mothers = (ChildModeMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "childModeMetadataError",
        "event": "failed update child mode extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update child mode extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update child mode extra data error"
    }
