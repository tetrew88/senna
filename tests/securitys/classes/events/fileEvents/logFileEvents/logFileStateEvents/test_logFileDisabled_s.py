"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileDisabled
    target = LogFileTarget()
