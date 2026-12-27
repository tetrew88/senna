"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileAccessDenied
    target = BytesConfigFileTarget()
