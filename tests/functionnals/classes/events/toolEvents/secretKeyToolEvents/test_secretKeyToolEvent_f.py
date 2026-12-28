"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.secretKeyToolEvents.secretKeyToolEvent import *
from classes.tools.secretKeyTools.secretKeyTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyToolEvent
    target = ToolTarget(SecretKeyTool)
