"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.encryptionToolEvents.encryptionToolEvent import *
from classes.tools.encryptionTools.encryptionTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptionToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptionToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptionToolEvent
    target = ToolTarget(EncryptionTool)
