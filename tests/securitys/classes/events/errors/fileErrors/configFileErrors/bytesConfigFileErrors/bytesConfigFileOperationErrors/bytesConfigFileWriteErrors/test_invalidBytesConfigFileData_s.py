"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.invalidBytesConfigFileData import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidBytesConfigFileData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidBytesConfigFileData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidBytesConfigFileData
    target = BytesConfigFileTarget()
