"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.bytesConfigFileExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileExpiredError
    target = BytesConfigFileTarget()
