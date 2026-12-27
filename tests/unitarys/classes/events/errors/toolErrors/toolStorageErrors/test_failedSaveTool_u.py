"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.failedSaveTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveTool
    target = ToolTarget()
    mothers = (ToolStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "toolStorageError",
        "event": "failed save tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save tool error",
        "classDescription": "class contained all basic information/functinality of a failed save tool error"
    }
