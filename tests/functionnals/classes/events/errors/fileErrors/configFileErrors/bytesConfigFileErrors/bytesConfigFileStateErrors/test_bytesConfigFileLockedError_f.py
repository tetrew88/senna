"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.bytesConfigFileLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileLockedError
    target = BytesConfigFileTarget()
