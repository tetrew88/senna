"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileAccessDenied
    target = BytesFileTarget()
