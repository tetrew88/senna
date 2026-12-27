"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileRegistered
    target = LogFileTarget()
