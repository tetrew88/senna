"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.logFileMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileMetadataError
    target = LogFileTarget()
