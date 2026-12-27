"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileTagRemoved
    target = LogFileTarget()
