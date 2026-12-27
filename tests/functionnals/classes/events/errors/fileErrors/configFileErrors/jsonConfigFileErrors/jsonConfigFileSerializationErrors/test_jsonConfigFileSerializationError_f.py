"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileSerializationErrors.jsonConfigFileSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileSerializationError
    target = JsonConfigFileTarget()
