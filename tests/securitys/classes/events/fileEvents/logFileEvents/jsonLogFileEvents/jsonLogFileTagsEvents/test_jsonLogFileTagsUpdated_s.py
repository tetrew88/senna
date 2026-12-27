"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileTagsUpdated
    target = JsonLogFileTarget()
