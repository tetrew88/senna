"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileTagAdded
    target = JsonLogFileTarget()
