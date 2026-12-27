"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.failedUpdateBytesFileTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesFileTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesFileTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesFileTags
    target = BytesFileTarget()
