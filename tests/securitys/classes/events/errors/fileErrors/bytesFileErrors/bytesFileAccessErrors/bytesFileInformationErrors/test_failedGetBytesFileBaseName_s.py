"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileBaseName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesFileBaseName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesFileBaseName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesFileBaseName
    target = BytesFileTarget()
