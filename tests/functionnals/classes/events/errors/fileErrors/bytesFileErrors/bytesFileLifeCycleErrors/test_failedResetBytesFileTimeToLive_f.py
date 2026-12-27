"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedResetBytesFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetBytesFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetBytesFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetBytesFileTimeToLive
    target = BytesFileTarget()
