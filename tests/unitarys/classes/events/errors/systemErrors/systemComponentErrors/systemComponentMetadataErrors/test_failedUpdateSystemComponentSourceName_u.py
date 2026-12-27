"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemComponentSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemComponentSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemComponentSourceName
    target = SystemComponentTarget()
    mothers = (SystemComponentMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "systemComponentMetadataError",
        "event": "failed update system component source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system component source name error",
        "classDescription": "class contained all basic information/functinality of a failed update system component source name error"
    }
