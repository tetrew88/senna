"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileOperationEvents.jsonLogFileManipulationEvents.jsonLogFileRotated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileRotated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileRotated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileRotated
    target = JsonLogFileTarget()
