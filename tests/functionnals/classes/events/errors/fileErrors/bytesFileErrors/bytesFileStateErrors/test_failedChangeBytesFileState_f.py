"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedChangeBytesFileState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeBytesFileState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeBytesFileState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeBytesFileState
    target = BytesFileTarget()
