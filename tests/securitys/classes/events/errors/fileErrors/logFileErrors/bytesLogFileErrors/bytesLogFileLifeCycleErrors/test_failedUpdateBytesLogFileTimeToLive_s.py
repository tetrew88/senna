"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedUpdateBytesLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesLogFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesLogFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesLogFileTimeToLive
    target = BytesLogFileTarget()
