"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.bytesConfigFileWriteError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileWriteError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileWriteError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileWriteError
    target = BytesConfigFileTarget()
