"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.bytesConfigFileWriteError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileWriteError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileWriteError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileWriteError
    target = BytesConfigFileTarget()
