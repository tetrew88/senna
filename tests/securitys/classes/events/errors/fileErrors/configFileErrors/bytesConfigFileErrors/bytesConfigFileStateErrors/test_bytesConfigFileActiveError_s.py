"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileActiveError
    target = BytesConfigFileTarget()
