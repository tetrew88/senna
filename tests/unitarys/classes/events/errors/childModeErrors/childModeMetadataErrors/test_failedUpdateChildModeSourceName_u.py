"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.failedUpdateChildModeSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateChildModeSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateChildModeSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateChildModeSourceName
    target = ChildModeTarget()
    mothers = (ChildModeMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "childModeMetadataError",
        "event": "failed update child mode source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update child mode source name error",
        "classDescription": "class contained all basic information/functinality of a failed update child mode source name error"
    }
