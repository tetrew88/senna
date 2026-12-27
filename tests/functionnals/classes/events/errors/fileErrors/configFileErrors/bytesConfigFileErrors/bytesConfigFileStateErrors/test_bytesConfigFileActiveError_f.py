"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileActiveError
    target = BytesConfigFileTarget()
