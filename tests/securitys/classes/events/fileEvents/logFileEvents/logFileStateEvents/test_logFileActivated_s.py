"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileActivated
    target = LogFileTarget()
