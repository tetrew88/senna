"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedCloneBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneBytesFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneBytesFile
    target = BytesFileTarget()
