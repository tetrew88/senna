"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.bytesConfigFileInformationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileInformationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileInformationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileInformationError
    target = BytesConfigFileTarget()
