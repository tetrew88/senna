"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileDeleted
    target = JsonLogFileTarget()
