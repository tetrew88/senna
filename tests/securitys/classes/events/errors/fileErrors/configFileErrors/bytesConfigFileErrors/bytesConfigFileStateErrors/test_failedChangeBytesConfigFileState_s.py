"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedChangeBytesConfigFileState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeBytesConfigFileState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeBytesConfigFileState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeBytesConfigFileState
    target = BytesConfigFileTarget()
