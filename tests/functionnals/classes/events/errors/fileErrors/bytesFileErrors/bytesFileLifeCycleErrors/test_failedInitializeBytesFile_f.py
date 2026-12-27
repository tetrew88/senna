"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedInitializeBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeBytesFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeBytesFile
    target = BytesFileTarget()
