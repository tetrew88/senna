"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileActivated
    target = JsonLogFileTarget()
