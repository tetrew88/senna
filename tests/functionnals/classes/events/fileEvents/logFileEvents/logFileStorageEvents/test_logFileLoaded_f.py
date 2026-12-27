"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileLoaded
    target = LogFileTarget()
