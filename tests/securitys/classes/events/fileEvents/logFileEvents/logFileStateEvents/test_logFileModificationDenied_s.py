"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileModificationDenied
    target = LogFileTarget()
