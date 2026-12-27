"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileAlreadyExists
    target = BytesFileTarget()
