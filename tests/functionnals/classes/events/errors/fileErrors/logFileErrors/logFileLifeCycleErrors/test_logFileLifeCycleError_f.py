"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.logFileLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileLifeCycleError
    target = LogFileTarget()
