"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedResetBytesFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetBytesFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetBytesFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetBytesFileTimeToLive
    target = BytesFileTarget()
