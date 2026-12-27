"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileSerializationErrors.bytesLogFileSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileSerializationError
    target = BytesLogFileTarget()
