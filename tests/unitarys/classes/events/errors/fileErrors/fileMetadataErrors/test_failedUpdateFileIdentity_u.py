"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFileIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFileIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFileIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFileIdentity
    target = FileTarget()
    mothers = (FileMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "fileMetadataError",
        "event": "failed update file identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update file identity error",
        "classDescription": "class contained all basic information/functinality of a failed update file identity error"
    }
