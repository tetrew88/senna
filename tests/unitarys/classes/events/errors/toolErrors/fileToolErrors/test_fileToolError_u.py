"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.fileToolError import *
from classes.tools.fileTools.fileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileToolError
    target = ToolTarget(FileTool)
    mothers = (FileToolEvent, ToolError)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "fileToolError",
        "event": "file tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file tool error",
        "classDescription": "class contained all basic information/functinality of all file tool error of the core"
    }
