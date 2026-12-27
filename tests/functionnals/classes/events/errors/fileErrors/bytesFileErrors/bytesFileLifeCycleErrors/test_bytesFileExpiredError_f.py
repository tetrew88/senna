"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.bytesFileExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileExpiredError
    target = BytesFileTarget()
