"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.failedUpdateBytesFileTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesFileTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesFileTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesFileTags
    target = BytesFileTarget()
