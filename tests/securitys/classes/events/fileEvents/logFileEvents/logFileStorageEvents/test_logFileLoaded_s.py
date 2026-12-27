"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileLoaded
    target = LogFileTarget()
