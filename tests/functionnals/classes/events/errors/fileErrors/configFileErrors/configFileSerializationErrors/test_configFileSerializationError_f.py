"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileSerializationErrors.configFileSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileSerializationError
    target = ConfigFileTarget()
