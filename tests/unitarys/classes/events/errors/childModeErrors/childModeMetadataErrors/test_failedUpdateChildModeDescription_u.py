"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.failedUpdateChildModeDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateChildModeDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateChildModeDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateChildModeDescription
    target = ChildModeTarget()
    mothers = (ChildModeMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "childModeMetadataError",
        "event": "failed update child mode description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update child mode description error",
        "classDescription": "class contained all basic information/functinality of a failed update child mode description error"
    }
