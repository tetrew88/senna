"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileCopied import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileCopied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileCopied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileCopied
    target = JsonLogFileTarget()
