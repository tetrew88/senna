"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileUnregistered
    target = LogFileTarget()
