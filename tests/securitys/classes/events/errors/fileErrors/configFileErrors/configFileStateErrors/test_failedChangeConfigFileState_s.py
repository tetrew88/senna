"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedChangeConfigFileState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeConfigFileState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeConfigFileState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeConfigFileState
    target = ConfigFileTarget()
