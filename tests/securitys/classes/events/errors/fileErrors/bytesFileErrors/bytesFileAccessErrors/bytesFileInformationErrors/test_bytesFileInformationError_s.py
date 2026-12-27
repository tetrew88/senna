"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.bytesFileInformationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileInformationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileInformationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileInformationError
    target = BytesFileTarget()
