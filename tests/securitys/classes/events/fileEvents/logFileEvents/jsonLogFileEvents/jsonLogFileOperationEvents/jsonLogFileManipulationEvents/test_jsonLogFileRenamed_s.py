"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileRenamed
    target = JsonLogFileTarget()
