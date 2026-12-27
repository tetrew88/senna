"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileSerializationErrors.configFileSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileSerializationError
    target = ConfigFileTarget()
