"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesFilePath
    target = BytesFileTarget()
