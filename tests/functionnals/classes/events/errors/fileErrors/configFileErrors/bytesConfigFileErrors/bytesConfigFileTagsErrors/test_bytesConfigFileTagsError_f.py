"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileTagsErrors.bytesConfigFileTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileTagsError
    target = BytesConfigFileTarget()
