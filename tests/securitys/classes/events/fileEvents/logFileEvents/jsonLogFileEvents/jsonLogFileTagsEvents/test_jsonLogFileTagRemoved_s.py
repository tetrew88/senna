"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileTagRemoved
    target = JsonLogFileTarget()
