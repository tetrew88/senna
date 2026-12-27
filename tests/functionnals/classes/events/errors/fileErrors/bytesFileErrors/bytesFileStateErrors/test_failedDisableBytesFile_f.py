"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedDisableBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableBytesFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableBytesFile
    target = BytesFileTarget()
