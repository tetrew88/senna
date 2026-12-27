"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileInactiveError
    target = BytesFileTarget()
