"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileActivated
    target = LogFileTarget()
