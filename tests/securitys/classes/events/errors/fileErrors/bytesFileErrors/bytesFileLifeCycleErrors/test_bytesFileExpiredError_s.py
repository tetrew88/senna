"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.bytesFileExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileExpiredError
    target = BytesFileTarget()
