"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolSaved
    target = ToolTarget()
