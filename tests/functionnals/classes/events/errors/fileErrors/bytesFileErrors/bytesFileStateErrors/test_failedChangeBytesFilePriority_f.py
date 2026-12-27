"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedChangeBytesFilePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeBytesFilePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeBytesFilePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeBytesFilePriority
    target = BytesFileTarget()
