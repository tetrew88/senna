"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileReadOnlyError
    target = BytesConfigFileTarget()
