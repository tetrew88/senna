"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileReadOnlyError
    target = BytesConfigFileTarget()
