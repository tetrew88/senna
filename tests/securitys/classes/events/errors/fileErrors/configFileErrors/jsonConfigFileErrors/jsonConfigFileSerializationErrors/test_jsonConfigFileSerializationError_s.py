"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileSerializationErrors.jsonConfigFileSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileSerializationError
    target = JsonConfigFileTarget()
