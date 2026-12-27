"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.jsonLogFileMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileMetadataError
    target = JsonLogFileTarget()
