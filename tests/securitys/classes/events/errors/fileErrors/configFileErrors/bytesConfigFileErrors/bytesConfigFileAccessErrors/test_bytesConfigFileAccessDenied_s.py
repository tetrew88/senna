"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileAccessDenied
    target = BytesConfigFileTarget()
