"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileNotConform
    target = BytesConfigFileTarget()
