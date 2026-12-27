"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileTagAdded
    target = JsonLogFileTarget()
