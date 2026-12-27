"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileOperationError
    target = BytesConfigFileTarget()
