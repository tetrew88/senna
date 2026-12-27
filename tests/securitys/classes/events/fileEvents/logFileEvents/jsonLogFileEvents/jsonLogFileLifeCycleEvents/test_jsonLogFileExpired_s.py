"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileExpired
    target = JsonLogFileTarget()
