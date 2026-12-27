"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolSaved
    target = ToolTarget()
