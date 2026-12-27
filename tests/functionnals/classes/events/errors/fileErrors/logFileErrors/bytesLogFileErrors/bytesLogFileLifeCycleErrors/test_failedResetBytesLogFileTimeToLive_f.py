"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedResetBytesLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetBytesLogFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetBytesLogFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetBytesLogFileTimeToLive
    target = BytesLogFileTarget()
