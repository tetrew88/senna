"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.logFileMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileMetadataError
    target = LogFileTarget()
