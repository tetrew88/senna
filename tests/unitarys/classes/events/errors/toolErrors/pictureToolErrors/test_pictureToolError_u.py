"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.pictureToolErrors.pictureToolError import *
from classes.tools.qtTools.pictureTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_pictureToolError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PictureToolError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PictureToolError
    target = ToolTarget(PictureTool)
    mothers = (PictureToolEvent, ToolError)
    defaultValues = {
        "pictureValue": "",
        "pictureOperation": "",
        "eventType": "pictureToolError",
        "event": "picture tool error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of picture tool error",
        "classDescription": "class contained all basic information/functinality of all picture tool error of the core"
    }
