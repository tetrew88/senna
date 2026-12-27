"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileSerializationErrors.bytesFileSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileSerializationError
    target = BytesFileTarget()
