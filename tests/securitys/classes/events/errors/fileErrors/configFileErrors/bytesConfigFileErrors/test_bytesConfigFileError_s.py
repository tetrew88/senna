"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileError
    target = BytesConfigFileTarget()
