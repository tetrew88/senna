"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedActivateBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateBytesFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateBytesFile
    target = BytesFileTarget()
