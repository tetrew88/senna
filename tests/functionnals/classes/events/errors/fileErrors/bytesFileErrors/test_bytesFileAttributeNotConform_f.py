"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileAttributeNotConform
    target = BytesFileTarget()
