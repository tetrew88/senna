"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileAttributeNotConform
    target = BytesFileTarget()
