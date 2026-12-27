"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedChangeJsonConfigFileState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeJsonConfigFileState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeJsonConfigFileState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeJsonConfigFileState
    target = JsonConfigFileTarget()
