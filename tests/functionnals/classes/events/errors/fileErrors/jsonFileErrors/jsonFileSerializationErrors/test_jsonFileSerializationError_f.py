"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileSerializationErrors.jsonFileSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileSerializationError
    target = JsonFileTarget()
