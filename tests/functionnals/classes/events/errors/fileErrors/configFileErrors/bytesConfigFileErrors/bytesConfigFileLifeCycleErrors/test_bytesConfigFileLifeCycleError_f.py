"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.bytesConfigFileLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileLifeCycleError
    target = BytesConfigFileTarget()
