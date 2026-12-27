"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedChangeBytesFilePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeBytesFilePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeBytesFilePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeBytesFilePriority
    target = BytesFileTarget()
