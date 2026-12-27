"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.failedInspectBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectBytesFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectBytesFile
    target = BytesFileTarget()
