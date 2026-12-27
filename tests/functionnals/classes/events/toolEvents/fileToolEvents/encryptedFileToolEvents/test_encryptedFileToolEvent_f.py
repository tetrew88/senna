"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.encryptedFileToolEvents.encryptedFileToolEvent import *
from classes.tools.fileTools.encryptedFileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileToolEvent
    target = ToolTarget(EncryptedFileTool)
