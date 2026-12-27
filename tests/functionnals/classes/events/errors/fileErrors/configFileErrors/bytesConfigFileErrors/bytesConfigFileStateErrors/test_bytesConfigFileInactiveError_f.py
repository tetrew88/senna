"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileInactiveError
    target = BytesConfigFileTarget()
