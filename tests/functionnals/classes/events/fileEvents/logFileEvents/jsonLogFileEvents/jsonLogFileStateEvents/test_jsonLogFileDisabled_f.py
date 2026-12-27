"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileDisabled
    target = JsonLogFileTarget()
