"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedChangeBytesConfigFileState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeBytesConfigFileState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeBytesConfigFileState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeBytesConfigFileState
    target = BytesConfigFileTarget()
