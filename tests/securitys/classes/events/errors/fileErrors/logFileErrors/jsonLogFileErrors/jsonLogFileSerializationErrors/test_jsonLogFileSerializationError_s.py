"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileSerializationErrors.jsonLogFileSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileSerializationError
    target = JsonLogFileTarget()
