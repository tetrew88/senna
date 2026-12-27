"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.jsonFileToolEvents.jsonFileToolEvent import *
from classes.tools.fileTools.jsonFileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileToolEvent
    target = ToolTarget(JsonFileTool)
