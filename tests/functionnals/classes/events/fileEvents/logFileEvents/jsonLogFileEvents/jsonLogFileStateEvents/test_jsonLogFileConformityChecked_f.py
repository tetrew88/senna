"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileConformityChecked
    target = JsonLogFileTarget()
