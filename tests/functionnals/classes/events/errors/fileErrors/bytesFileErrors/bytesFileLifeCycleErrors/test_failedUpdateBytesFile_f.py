"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedUpdateBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesFile
    target = BytesFileTarget()
