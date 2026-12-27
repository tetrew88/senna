"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.jsonFileToolEvents.jsonFileToolEvent import *
from classes.tools.fileTools.jsonFileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileToolEvent
    target = ToolTarget(JsonFileTool)
