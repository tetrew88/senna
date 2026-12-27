"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileSerializationErrors.bytesFileSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileSerializationError
    target = BytesFileTarget()
