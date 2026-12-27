"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesConfigFileName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesConfigFileName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesConfigFileName
    target = BytesConfigFileTarget()
