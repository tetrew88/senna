"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileSerializationErrors.logFileSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileSerializationError
    target = LogFileTarget()
