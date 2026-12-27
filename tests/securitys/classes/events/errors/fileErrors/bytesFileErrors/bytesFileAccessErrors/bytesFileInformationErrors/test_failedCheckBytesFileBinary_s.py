"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileBinary import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesFileBinary_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesFileBinary

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesFileBinary
    target = BytesFileTarget()
