"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.jsonLogFileMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileMetadataError
    target = JsonLogFileTarget()
