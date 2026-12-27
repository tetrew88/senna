"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileAttributeNotConform
    target = BytesConfigFileTarget()
