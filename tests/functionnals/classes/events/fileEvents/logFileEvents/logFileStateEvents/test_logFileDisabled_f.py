"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileDisabled
    target = LogFileTarget()
