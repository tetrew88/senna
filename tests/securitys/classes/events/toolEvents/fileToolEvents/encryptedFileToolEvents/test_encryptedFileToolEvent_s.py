"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.encryptedFileToolEvents.encryptedFileToolEvent import *
from classes.tools.fileTools.encryptedFileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileToolEvent
    target = ToolTarget(EncryptedFileTool)
