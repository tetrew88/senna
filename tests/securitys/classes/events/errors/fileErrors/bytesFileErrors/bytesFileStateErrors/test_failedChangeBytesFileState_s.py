"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedChangeBytesFileState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeBytesFileState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeBytesFileState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeBytesFileState
    target = BytesFileTarget()
