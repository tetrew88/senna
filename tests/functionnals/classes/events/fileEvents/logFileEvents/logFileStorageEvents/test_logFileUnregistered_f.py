"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileUnregistered
    target = LogFileTarget()
