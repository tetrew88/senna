"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFilePermissions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesConfigFilePermissions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesConfigFilePermissions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesConfigFilePermissions
    target = BytesConfigFileTarget()
