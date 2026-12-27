"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFileSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFileSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFileSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFileSourceName
    target = FileTarget()
    mothers = (FileMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "fileMetadataError",
        "event": "failed update file source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update file source name error",
        "classDescription": "class contained all basic information/functinality of a failed update file source name error"
    }
