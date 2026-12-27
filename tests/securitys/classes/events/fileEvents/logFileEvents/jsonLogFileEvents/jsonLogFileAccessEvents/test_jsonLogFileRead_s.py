"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileRead import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileRead_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileRead

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileRead
    target = JsonLogFileTarget()
