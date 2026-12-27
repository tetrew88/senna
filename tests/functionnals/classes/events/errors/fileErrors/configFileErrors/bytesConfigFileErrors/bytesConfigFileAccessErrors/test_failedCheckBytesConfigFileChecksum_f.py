"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.failedCheckBytesConfigFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesConfigFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesConfigFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBytesConfigFileChecksum
    target = BytesConfigFileTarget()
