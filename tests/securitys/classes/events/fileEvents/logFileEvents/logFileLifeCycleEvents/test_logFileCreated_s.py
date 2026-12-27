"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileCreated
    target = LogFileTarget()
