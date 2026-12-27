"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileRead import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileRead_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileRead

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileRead
    target = LogFileTarget()
