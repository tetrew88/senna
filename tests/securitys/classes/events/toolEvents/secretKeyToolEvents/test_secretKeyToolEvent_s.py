"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.secretKeyToolEvents.secretKeyToolEvent import *
from classes.tools.secretKeyTools.secretKeyTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyToolEvent
    target = ToolTarget(SecretKeyTool)
