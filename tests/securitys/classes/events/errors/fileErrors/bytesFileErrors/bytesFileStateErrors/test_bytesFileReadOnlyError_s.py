"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileReadOnlyError
    target = BytesFileTarget()
