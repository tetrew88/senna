"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileBaseName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesConfigFileBaseName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesConfigFileBaseName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesConfigFileBaseName
    target = BytesConfigFileTarget()
