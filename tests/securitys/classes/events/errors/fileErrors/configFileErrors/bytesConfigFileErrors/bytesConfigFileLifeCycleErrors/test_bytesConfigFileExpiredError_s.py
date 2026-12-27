"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.bytesConfigFileExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileExpiredError
    target = BytesConfigFileTarget()
