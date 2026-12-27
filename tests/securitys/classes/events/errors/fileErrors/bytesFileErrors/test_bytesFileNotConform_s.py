"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileNotConform
    target = BytesFileTarget()
