"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileOperationError
    target = BytesConfigFileTarget()
