"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.logFileToolEvents.encryptedLogFileToolEvents.encryptedLogFileToolEvent import *
from classes.tools.fileTools.logFileTools.encryptedLogFileTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileToolEvent
    target = ToolTarget(EncryptedLogFileTool)
