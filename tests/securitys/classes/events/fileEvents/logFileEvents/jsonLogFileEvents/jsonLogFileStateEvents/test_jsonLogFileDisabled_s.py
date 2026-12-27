"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileDisabled
    target = JsonLogFileTarget()
