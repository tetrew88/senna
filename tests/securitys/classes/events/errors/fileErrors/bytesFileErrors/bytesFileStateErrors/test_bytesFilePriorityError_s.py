"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFilePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFilePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFilePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFilePriorityError
    target = BytesFileTarget()
