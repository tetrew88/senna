"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesFileName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesFileName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesFileName
    target = BytesFileTarget()
