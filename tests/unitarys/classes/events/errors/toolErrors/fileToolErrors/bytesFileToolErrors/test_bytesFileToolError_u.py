"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.bytesFileToolErrors.bytesFileToolError import *
from classes.tools.fileTools.bytesFileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileToolError
    target = ToolTarget(BytesFileTool)
    mothers = (BytesFileToolEvent, FileToolError)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "bytesFileToolError",
        "event": "bytes file tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file tool error",
        "classDescription": "class contained all basic information/functinality of all bytes file tool error of the core"
    }
