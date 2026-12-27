"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileSerializationErrors.jsonFileSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileSerializationError
    target = JsonFileTarget()
