"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.failedLoadTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadTool_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadTool

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadTool
    target = ToolTarget()
    mothers = (ToolStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "toolStorageError",
        "event": "failed load tool",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load tool error",
        "classDescription": "class contained all basic information/functinality of a failed load tool error"
    }
