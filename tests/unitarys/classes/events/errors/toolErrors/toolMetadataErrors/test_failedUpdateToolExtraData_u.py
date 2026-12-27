"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateToolExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateToolExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateToolExtraData
    target = ToolTarget()
    mothers = (ToolMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "toolMetadataError",
        "event": "failed update tool extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update tool extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update tool extra data error"
    }
