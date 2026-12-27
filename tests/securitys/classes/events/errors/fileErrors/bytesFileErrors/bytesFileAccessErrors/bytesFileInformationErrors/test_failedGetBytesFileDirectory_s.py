"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileDirectory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesFileDirectory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesFileDirectory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesFileDirectory
    target = BytesFileTarget()
