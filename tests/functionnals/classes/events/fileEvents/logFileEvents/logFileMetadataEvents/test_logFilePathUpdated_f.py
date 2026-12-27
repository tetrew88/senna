"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFilePathUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFilePathUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFilePathUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFilePathUpdated
    target = LogFileTarget()
