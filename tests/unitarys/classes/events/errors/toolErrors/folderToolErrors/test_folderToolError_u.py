"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.folderToolErrors.folderToolError import *
from classes.tools.folderTools.folderTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderToolError
    target = ToolTarget(FolderTool)
    mothers = (FolderToolEvent, ToolError)
    defaultValues = {
        "folderPath": "",
        "folderAction": "",
        "eventType": "folderToolError",
        "event": "folder tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder tool error",
        "classDescription": "class contained all basic information/functinality of all folder tool error of the core"
    }
