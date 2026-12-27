"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileValidityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileValidityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileValidityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileValidityChecked
    target = JsonLogFileTarget()
