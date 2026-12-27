"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFilePath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesFilePath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesFilePath

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesFilePath
    target = BytesFileTarget()
