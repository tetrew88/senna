"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.logFileExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileExpiredError
    target = LogFileTarget()
