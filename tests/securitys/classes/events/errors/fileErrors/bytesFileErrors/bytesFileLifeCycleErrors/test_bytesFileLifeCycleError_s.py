"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.bytesFileLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileLifeCycleError
    target = BytesFileTarget()
