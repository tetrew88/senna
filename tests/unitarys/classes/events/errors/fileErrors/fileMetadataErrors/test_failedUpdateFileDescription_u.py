"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFileDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFileDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFileDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFileDescription
    target = FileTarget()
    mothers = (FileMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "fileMetadataError",
        "event": "failed update file description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update file description error",
        "classDescription": "class contained all basic information/functinality of a failed update file description error"
    }
