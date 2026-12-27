"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileWriteEvents.jsonLogFileWritten import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileWritten_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileWritten

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileWritten
    target = JsonLogFileTarget()
