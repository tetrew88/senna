"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileTagsUpdated
    target = LogFileTarget()
