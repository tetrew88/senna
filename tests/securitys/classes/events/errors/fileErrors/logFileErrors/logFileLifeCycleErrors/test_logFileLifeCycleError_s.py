"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.logFileLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileLifeCycleError
    target = LogFileTarget()
