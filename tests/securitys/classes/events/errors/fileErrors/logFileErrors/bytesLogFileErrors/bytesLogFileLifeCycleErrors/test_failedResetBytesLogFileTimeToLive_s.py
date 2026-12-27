"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedResetBytesLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetBytesLogFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetBytesLogFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetBytesLogFileTimeToLive
    target = BytesLogFileTarget()
