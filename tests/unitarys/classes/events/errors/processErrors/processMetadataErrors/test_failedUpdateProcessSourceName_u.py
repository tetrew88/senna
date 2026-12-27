"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.failedUpdateProcessSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessSourceName
    target = ProcessTarget()
    mothers = (ProcessMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "processMetadataError",
        "event": "failed update process source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update process source name error",
        "classDescription": "class contained all basic information/functinality of a failed update process source name error"
    }
