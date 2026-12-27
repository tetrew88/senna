"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemSourceName
    target = SystemTarget()
    mothers = (SystemMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "systemMetadataError",
        "event": "failed update system source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system source name error",
        "classDescription": "class contained all basic information/functinality of a failed update system source name error"
    }
