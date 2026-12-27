"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileSymlink import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesConfigFileSymlink_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesConfigFileSymlink

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesConfigFileSymlink
    target = BytesConfigFileTarget()
