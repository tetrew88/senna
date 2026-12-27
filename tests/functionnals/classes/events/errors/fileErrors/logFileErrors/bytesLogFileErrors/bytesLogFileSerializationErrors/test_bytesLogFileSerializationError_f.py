"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileSerializationErrors.bytesLogFileSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileSerializationError
    target = BytesLogFileTarget()
