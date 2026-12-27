"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.logFileExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileExpiredError
    target = LogFileTarget()
