"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.fileToolEvents.logFileToolEvents.encryptedLogFileToolEvents.encryptedLogFileToolEvent import *
from classes.tools.fileTools.logFileTools.encryptedLogFileTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileToolEvent
    target = ToolTarget(EncryptedLogFileTool)
