"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedCheckBytesConfigFileBinary import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesConfigFileBinary_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesConfigFileBinary

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesConfigFileBinary
    target = BytesConfigFileTarget()
