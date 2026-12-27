"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileExtraDataUpdated
    target = LogFileTarget()
