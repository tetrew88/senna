"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.pictureToolEvents.pictureToolEvent import *
from classes.tools.qtTools.pictureTool import *
from tests.commons.commonTargetEventTests_u import *

class Test_pictureToolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PictureToolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PictureToolEvent
    target = ToolTarget(PictureTool)
    mothers = (ToolEvent,)
    defaultValues = {
        "pictureValue": "",
        "pictureOperation": "",
        "eventType": "pictureToolEvent",
        "event": "picture tool event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of picture tool event",
        "classDescription": "class contained all basic information/functinality of all picture tool event of the core"
    }
