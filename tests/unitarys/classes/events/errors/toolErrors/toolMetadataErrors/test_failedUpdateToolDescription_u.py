"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateToolDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateToolDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateToolDescription
    target = ToolTarget()
    mothers = (ToolMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "toolMetadataError",
        "event": "failed update tool description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update tool description error",
        "classDescription": "class contained all basic information/functinality of a failed update tool description error"
    }
