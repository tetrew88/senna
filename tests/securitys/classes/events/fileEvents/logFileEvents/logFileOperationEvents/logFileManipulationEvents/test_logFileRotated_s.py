"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileOperationEvents.logFileManipulationEvents.logFileRotated import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileRotated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileRotated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileRotated
    target = LogFileTarget()
