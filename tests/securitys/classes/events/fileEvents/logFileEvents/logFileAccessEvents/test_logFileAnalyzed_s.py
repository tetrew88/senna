"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileAnalyzed import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileAnalyzed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileAnalyzed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileAnalyzed
    target = LogFileTarget()
