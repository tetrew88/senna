"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileStateError
    target = BytesConfigFileTarget()
