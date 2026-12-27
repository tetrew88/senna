"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedChangeConfigFileState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeConfigFileState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeConfigFileState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeConfigFileState
    target = ConfigFileTarget()
