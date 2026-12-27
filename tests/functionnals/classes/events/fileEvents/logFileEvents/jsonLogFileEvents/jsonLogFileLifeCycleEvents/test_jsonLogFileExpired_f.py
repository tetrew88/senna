"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileExpired
    target = JsonLogFileTarget()
