"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileModificationDenied
    target = LogFileTarget()
