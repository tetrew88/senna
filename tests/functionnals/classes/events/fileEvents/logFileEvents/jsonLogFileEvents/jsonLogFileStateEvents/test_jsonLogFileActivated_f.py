"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileActivated
    target = JsonLogFileTarget()
