"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileAlreadyExists
    target = BytesConfigFileTarget()
