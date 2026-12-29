"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.qtToolEvents.qtToolEvent import *
from classes.tools.qtTools.qtTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_qtToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the QtToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = QtToolEvent
    target = ToolTarget(QtTool)
