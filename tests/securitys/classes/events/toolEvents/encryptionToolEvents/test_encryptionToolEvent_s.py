"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.encryptionToolEvents.encryptionToolEvent import *
from classes.tools.encryptionTools.encryptionTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptionToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptionToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptionToolEvent
    target = ToolTarget(EncryptionTool)
