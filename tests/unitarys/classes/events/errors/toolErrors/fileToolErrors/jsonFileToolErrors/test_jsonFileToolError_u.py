"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.jsonFileToolErrors.jsonFileToolError import *
from classes.tools.fileTools.jsonFileTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileToolError
    target = ToolTarget(JsonFileTool)
    mothers = (JsonFileToolEvent, FileToolError)
    defaultValues = {
        "filePath": "",
        "fileAction": "",
        "eventType": "jsonFileToolError",
        "event": "json file tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file tool error",
        "classDescription": "class contained all basic information/functinality of all json file tool error of the core"
    }
