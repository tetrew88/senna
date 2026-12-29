"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.qtToolEvents.qtToolEvent import *
from classes.tools.qtTools.qtTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_qtToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the QtToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = QtToolEvent
    target = ToolTarget(QtTool)
