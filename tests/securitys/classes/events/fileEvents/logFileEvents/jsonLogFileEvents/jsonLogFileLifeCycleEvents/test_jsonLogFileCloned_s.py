"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileCloned
    target = JsonLogFileTarget()
