"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileTagRemoved
    target = JsonLogFileTarget()
