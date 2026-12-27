"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileCloned
    target = JsonLogFileTarget()
