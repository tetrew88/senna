"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileWriteEvents.jsonLogFileAppended import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileAppended_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileAppended

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileAppended
    target = JsonLogFileTarget()
