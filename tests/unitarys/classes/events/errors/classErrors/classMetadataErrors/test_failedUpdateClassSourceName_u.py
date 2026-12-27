"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateClassSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateClassSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateClassSourceName
    target = MainClassTarget()
    mothers = (ClassMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "classMetadataError",
        "event": "failed update class source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update class source name error",
        "classDescription": "class contained all basic information/functinality of a failed update class source name error"
    }
