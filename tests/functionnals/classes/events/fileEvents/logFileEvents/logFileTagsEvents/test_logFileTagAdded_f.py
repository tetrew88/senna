"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileTagAdded
    target = LogFileTarget()
