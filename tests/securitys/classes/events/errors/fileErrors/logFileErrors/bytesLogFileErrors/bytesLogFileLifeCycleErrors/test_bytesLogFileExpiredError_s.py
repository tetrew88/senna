"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.bytesLogFileExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileExpiredError
    target = BytesLogFileTarget()
