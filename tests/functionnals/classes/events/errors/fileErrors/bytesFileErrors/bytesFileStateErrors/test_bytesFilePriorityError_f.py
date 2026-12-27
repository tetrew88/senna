"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFilePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFilePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFilePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFilePriorityError
    target = BytesFileTarget()
