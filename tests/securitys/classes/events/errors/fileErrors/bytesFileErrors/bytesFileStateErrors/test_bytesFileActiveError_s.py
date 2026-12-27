"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileActiveError
    target = BytesFileTarget()
