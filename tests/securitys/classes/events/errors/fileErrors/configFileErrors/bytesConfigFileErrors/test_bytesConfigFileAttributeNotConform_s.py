"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileAttributeNotConform
    target = BytesConfigFileTarget()
