"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.bytesConfigFileLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileLifeCycleError
    target = BytesConfigFileTarget()
