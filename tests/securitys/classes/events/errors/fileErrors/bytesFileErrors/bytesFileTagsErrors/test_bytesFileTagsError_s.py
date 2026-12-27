"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.bytesFileTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileTagsError
    target = BytesFileTarget()
