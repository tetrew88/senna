"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateToolSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateToolSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateToolSourceName
    target = ToolTarget()
    mothers = (ToolMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "toolMetadataError",
        "event": "failed update tool source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update tool source name error",
        "classDescription": "class contained all basic information/functinality of a failed update tool source name error"
    }
