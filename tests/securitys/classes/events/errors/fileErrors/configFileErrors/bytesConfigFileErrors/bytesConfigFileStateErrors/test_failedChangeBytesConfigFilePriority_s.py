"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedChangeBytesConfigFilePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeBytesConfigFilePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeBytesConfigFilePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeBytesConfigFilePriority
    target = BytesConfigFileTarget()
