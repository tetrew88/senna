"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileTagsUpdated
    target = LogFileTarget()
