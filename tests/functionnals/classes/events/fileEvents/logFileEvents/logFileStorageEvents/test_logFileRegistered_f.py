"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileRegistered
    target = LogFileTarget()
