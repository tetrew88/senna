"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.bytesFileLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileLifeCycleError
    target = BytesFileTarget()
